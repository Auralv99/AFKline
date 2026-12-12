import asyncio
import inspect
import json
import logging
import os

from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives import serialization

from . import buffer
from .buffer import Reader
from .connection import Connection
from .session import MinecraftSession, SessionAuthenticationError, join_server
from .text import parse_reason
from .versions import PROTOCOLS

log = logging.getLogger("AFKline")

READ_TIMEOUT = 30

PACK_ACCEPTED = 3
PACK_LOADED = 0


class Disconnected(Exception):
    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


class UnsupportedVersion(Exception):
    pass


class UnsupportedServer(Exception):
    pass


def find_protocol(version):
    for entry in PROTOCOLS.values():
        if version in entry["names"]:
            return entry
    raise UnsupportedVersion(f"지원하지 않는 버전입니다: {version}")


def handshake(protocol, host, port, next_state):
    return buffer.varint(protocol) + buffer.string(host) + buffer.u16(port) + buffer.varint(next_state)


def read_encryption_request(payload):
    reader = Reader(payload)
    server_id = reader.string()
    rest = reader.rest()

    reader = Reader(rest)
    public_key = reader.read(reader.varint())
    verify_token = reader.read(reader.varint())
    should_authenticate = bool(reader.read(1)[0]) if reader.pos < len(rest) else True
    if reader.pos != len(rest):
        raise ValueError("암호화 요청 패킷 형식이 올바르지 않습니다")
    return server_id, public_key, verify_token, should_authenticate


async def detect_protocol(host, port):
    conn = await Connection.open(host, port)
    try:
        await conn.send(0x00, handshake(-1, host, port, 1))
        await conn.send(0x00)
        _, payload = await asyncio.wait_for(conn.read_packet({0x00}), 10)
        status = json.loads(Reader(payload).string())
        return status["version"]["protocol"]
    finally:
        conn.close()


class IdleBot:
    __slots__ = (
        "host", "port", "session", "username", "version", "proto",
        "view_distance", "reconnect", "reconnect_delay", "max_reconnect_delay",
        "connected", "_handlers", "_conn", "_stop", "_state", "_auth_completed",
        "_loaded_sent", "_joined",
    )

    def __init__(self, host, session: MinecraftSession, port=25565, version=None, view_distance=2,
                 reconnect=True, reconnect_delay=5, max_reconnect_delay=60):
        self.host = host
        self.port = port
        if not isinstance(session, MinecraftSession):
            raise TypeError("session must be a MinecraftSession")
        self.session = session
        self.username = session.username
        self.version = version
        self.proto = find_protocol(version) if version else None
        self.view_distance = view_distance
        self.reconnect = reconnect
        self.reconnect_delay = reconnect_delay
        self.max_reconnect_delay = max_reconnect_delay

        self.connected = False
        self._handlers = {}
        self._conn = None
        self._stop = None
        self._state = None
        self._auth_completed = False

    def on(self, event, callback=None):
        if callback is None:
            return lambda func: self.on(event, func)
        self._handlers.setdefault(event, []).append(callback)
        return callback

    async def _emit(self, event, *args):
        for callback in self._handlers.get(event, []):
            result = callback(*args)
            if inspect.isawaitable(result):
                await result

    def run(self):
        asyncio.run(self.start())

    async def start(self):
        self._stop = asyncio.Event()
        delay = self.reconnect_delay

        while not self._stop.is_set():
            try:
                await self._session()
                reason = "연결이 끊어졌습니다"
            except Disconnected as error:
                reason = error.reason
            except UnsupportedVersion:
                raise
            except UnsupportedServer:
                raise
            except SessionAuthenticationError:
                raise
            except (OSError, EOFError, ValueError, asyncio.TimeoutError) as error:
                reason = f"{type(error).__name__}: {error}"

            if self.connected:
                delay = self.reconnect_delay
            self.connected = False
            self._conn = None

            log.info("%s 접속 끊김: %s", self.username, reason)
            await self._emit("disconnect", reason)

            if self._stop.is_set() or not self.reconnect:
                break

            log.info("%s %d초 후 재접속", self.username, delay)
            await self._emit("reconnect", delay)
            try:
                await asyncio.wait_for(self._stop.wait(), delay)
            except asyncio.TimeoutError:
                pass
            delay = min(delay * 2, self.max_reconnect_delay)

    def stop(self):
        if self._stop:
            self._stop.set()
        if self._conn:
            self._conn.close()

    async def _session(self):
        if self.proto is None:
            number = await detect_protocol(self.host, self.port)
            if number not in PROTOCOLS:
                raise UnsupportedVersion(f"지원하지 않는 프로토콜 번호입니다: {number}")
            self.proto = PROTOCOLS[number]

        packet_names = {
            state: {packet_id: name for name, packet_id in packets["in"].items()}
            for state, packets in self.proto["packets"].items()
        }
        self._conn = await Connection.open(self.host, self.port)
        self._loaded_sent = False
        self._joined = False
        self._auth_completed = False
        try:
            await self._conn.send(0x00, handshake(self.proto["protocol"], self.host, self.port, 2))
            await self._send("login", "login_start", self._login_start())

            self._state = "login"
            while True:
                names = packet_names[self._state]

                packet_id, payload = await asyncio.wait_for(
                    self._conn.read_packet(names), READ_TIMEOUT)
                if payload is None:
                    continue

                name = names[packet_id]
                handler = getattr(self, f"_{self._state}_{name}", None) or getattr(self, f"_any_{name}")
                self._state = await handler(payload) or self._state
        finally:
            self._conn.close()

    async def _send(self, state, name, payload=b""):
        packet_id = self.proto["packets"][state]["out"].get(name)
        if packet_id is not None:
            await self._conn.send(packet_id, payload)

    def _login_start(self):
        parts = {
            "username": buffer.string(self.username),
            "uuid": self.session.uuid.bytes,
            "absent": buffer.boolean(False),
        }
        return b"".join(parts[field] for field in self.proto["login_start"])

    def _settings(self):
        values = {
            "locale": "en_us",
            "viewDistance": self.view_distance,
            "chatFlags": 2,
            "chatColors": False,
            "skinParts": 0,
            "mainHand": 1,
            "disableTextFiltering": True,
            "enableTextFiltering": False,
            "enableServerListing": False,
            "particleStatus": 2,
        }
        writers = {
            "string": buffer.string,
            "i8": buffer.i8,
            "u8": buffer.u8,
            "bool": buffer.boolean,
            "varint": buffer.varint,
        }
        return b"".join(writers[kind](values[name]) for name, kind in self.proto["settings"])

    def _reason(self, payload):
        is_nbt = self.proto["nbt_reason"] and self._state != "login"
        return parse_reason(payload, is_nbt)

    async def _login_encryption_begin(self, payload):
        server_id, public_key_der, verify_token, should_authenticate = read_encryption_request(payload)
        if not should_authenticate:
            raise UnsupportedServer("온라인 인증이 활성화된 서버만 지원합니다")

        public_key = serialization.load_der_public_key(public_key_der)
        if not isinstance(public_key, rsa.RSAPublicKey):
            raise UnsupportedServer("지원하지 않는 서버 암호화 키입니다")

        shared_secret = os.urandom(16)
        encrypted_secret = public_key.encrypt(
            shared_secret,
            padding.PKCS1v15(),
        )
        encrypted_token = public_key.encrypt(
            verify_token,
            padding.PKCS1v15(),
        )

        encryption_response = (
            buffer.varint(len(encrypted_secret))
            + encrypted_secret
            + buffer.varint(len(encrypted_token))
            + encrypted_token
        )
        await self._conn.send(0x01, encryption_response)
        self._conn.enable_encryption(shared_secret)
        await asyncio.to_thread(
            join_server,
            self.session,
            server_id,
            public_key_der,
            shared_secret,
        )
        self._auth_completed = True

    async def _login_compress(self, payload):
        self._conn.threshold = Reader(payload).varint()

    async def _login_login_plugin_request(self, payload):
        message_id = Reader(payload).varint()
        await self._send("login", "login_plugin_response",
                         buffer.varint(message_id) + buffer.boolean(False))

    async def _login_success(self, payload):
        if not self._auth_completed:
            raise UnsupportedServer("온라인 인증이 활성화된 서버만 지원합니다")
        if self.proto["configuration"]:
            await self._send("login", "login_acknowledged")
            await self._send("configuration", "settings", self._settings())
            return "configuration"
        return "play"

    async def _configuration_finish_configuration(self, payload):
        await self._send("configuration", "finish_configuration")
        return "play"

    async def _configuration_select_known_packs(self, payload):
        await self._send("configuration", "select_known_packs", payload)

    async def _configuration_code_of_conduct(self, payload):
        await self._send("configuration", "accept_code_of_conduct")

    async def _play_login(self, payload):
        if not self.proto["configuration"]:
            await self._send("play", "settings", self._settings())
        if not self._joined:
            self._joined = True
            self.connected = True
            log.info("%s 접속 완료 (%s)", self.username, self.proto["names"][-1])
            await self._emit("join")

    async def _play_position(self, payload):
        reader = Reader(payload)
        reader.skip(self.proto["teleport_offset"])
        await self._send("play", "teleport_confirm", buffer.varint(reader.varint()))

        if not self._loaded_sent:
            self._loaded_sent = True
            await self._send("play", "player_loaded")

    async def _play_start_configuration(self, payload):
        await self._send("play", "configuration_acknowledged")
        return "configuration"

    async def _any_disconnect(self, payload):
        raise Disconnected(self._reason(payload))

    _any_kick_disconnect = _any_disconnect

    async def _any_keep_alive(self, payload):
        await self._send(self._state, "keep_alive", payload)

    async def _any_ping(self, payload):
        await self._send(self._state, "pong", payload)

    async def _any_cookie_request(self, payload):
        key = Reader(payload).string()
        await self._send(self._state, "cookie_response",
                         buffer.string(key) + buffer.boolean(False))

    async def _any_add_resource_pack(self, payload):
        prefix = payload[:16] if self.proto["pack_uuid"] else b""
        await self._send(self._state, "resource_pack_receive", prefix + buffer.varint(PACK_ACCEPTED))
        await self._send(self._state, "resource_pack_receive", prefix + buffer.varint(PACK_LOADED))

    _any_resource_pack_send = _any_add_resource_pack
