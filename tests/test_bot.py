import asyncio
import struct

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

from AFKline import IdleBot, MinecraftSession, UnsupportedServer, buffer
from AFKline import bot as bot_module
from AFKline.session import MinecraftSession, _server_hash, join_server
from AFKline.buffer import Reader
from AFKline.connection import Connection
from AFKline.versions import PROTOCOLS

PROTO = PROTOCOLS[769]["packets"]


class Everything:
    def __contains__(self, item):
        return True


def test_session_hash_uses_signed_sha1():
    assert _server_hash("", b"", b"") == "-25c65c11a194b4f2cdaa40106a9fe76f5027f8f7"


def test_session_hash_uses_shared_secret_before_public_key():
    assert _server_hash("", b"public", b"secret") == "2d7cd5ec556d1734267e2a188cbaa5c37efb1ce3"


def test_offline_server_is_not_retried(monkeypatch):
    async def scenario():
        bot = IdleBot(
            "localhost",
            session=MinecraftSession("Tester", "00000000000000000000000000000001", "token"),
        )
        attempts = []

        async def reject_server(self):
            attempts.append(True)
            raise UnsupportedServer("offline mode")

        monkeypatch.setattr(bot_module.IdleBot, "_session", reject_server)
        try:
            await bot.start()
        except UnsupportedServer as error:
            assert str(error) == "offline mode"
        else:
            raise AssertionError("UnsupportedServer should propagate")
        assert len(attempts) == 1

    asyncio.run(scenario())


def test_session_from_launcher_data():
    session = MinecraftSession.from_launcher_data({
        "name": "Tester",
        "id": "00000000000000000000000000000001",
        "access_token": "secret",
    })
    assert session.username == "Tester"
    assert session.uuid.hex == "00000000000000000000000000000001"
    assert session.access_token == "secret"


def test_join_server_posts_profile_and_hash(monkeypatch):
    session = MinecraftSession(
        "Tester",
        "00000000000000000000000000000001",
        "secret",
    )
    captured = {}

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["body"] = request.data
        captured["timeout"] = timeout
        return Response()

    monkeypatch.setattr("AFKline.session.urllib.request.urlopen", fake_urlopen)
    join_server(session, "", b"public", b"secret")

    import json

    body = json.loads(captured["body"])
    assert captured["url"].endswith("/session/minecraft/join")
    assert captured["timeout"] == 15
    assert body == {
        "accessToken": "secret",
        "selectedProfile": "00000000000000000000000000000001",
        "serverId": _server_hash("", b"public", b"secret"),
    }


async def fake_server(reader, writer, log):
    conn = Connection(reader, writer)
    everything = Everything()

    await conn.read_packet(everything)
    await conn.read_packet(everything)

    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key().public_bytes(
        serialization.Encoding.DER,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    verify_token = b"challenge"
    encryption_request = (
        buffer.string("-")
        + buffer.varint(len(public_key))
        + public_key
        + buffer.varint(len(verify_token))
        + verify_token
        + buffer.boolean(True)
    )
    await conn.send(PROTO["login"]["in"]["encryption_begin"], encryption_request)
    _, payload = await conn.read_packet(everything)
    response = Reader(payload)
    encrypted_secret = response.read(response.varint())
    encrypted_token = response.read(response.varint())
    secret = private_key.decrypt(encrypted_secret, padding.PKCS1v15())
    assert private_key.decrypt(encrypted_token, padding.PKCS1v15()) == verify_token
    conn.enable_encryption(secret)

    await conn.send(PROTO["login"]["in"]["compress"], buffer.varint(64))
    conn.threshold = 64
    await conn.send(PROTO["login"]["in"]["success"])

    log.append(await conn.read_packet(everything))
    log.append(await conn.read_packet(everything))

    await conn.send(PROTO["configuration"]["in"]["finish_configuration"])
    log.append(await conn.read_packet(everything))

    await conn.send(PROTO["play"]["in"]["login"], b"\x00" * 300)
    await conn.send(PROTO["play"]["in"]["keep_alive"], struct.pack(">q", 1234))
    log.append(await conn.read_packet(everything))

    await conn.send(PROTO["play"]["in"]["position"], buffer.varint(9) + b"\x00" * 64)
    log.append(await conn.read_packet(everything))

    await conn.send(PROTO["play"]["in"]["kick_disconnect"], b"\x08\x00\x03bye")
    await asyncio.sleep(0.1)
    writer.close()


def test_full_session(monkeypatch):
    async def scenario():
        monkeypatch.setattr(bot_module, "join_server", lambda *args: None)
        log = []
        server = await asyncio.start_server(lambda r, w: fake_server(r, w, log), "127.0.0.1", 0)
        port = server.sockets[0].getsockname()[1]

        bot = IdleBot(
            "127.0.0.1",
            session=MinecraftSession(
                username="Tester",
                uuid="00000000-0000-0000-0000-000000000001",
                access_token="test-token",
            ),
            port=port,
            version="1.21.4",
            reconnect=False,
        )
        events = []
        bot.on("join", lambda: events.append("join"))
        bot.on("disconnect", lambda reason: events.append(reason))

        await asyncio.wait_for(bot.start(), 5)
        server.close()
        return log, events

    log, events = asyncio.run(scenario())
    out = {"login": PROTO["login"]["out"], "configuration": PROTO["configuration"]["out"],
           "play": PROTO["play"]["out"]}

    assert log[0][0] == out["login"]["login_acknowledged"]
    assert log[1][0] == out["configuration"]["settings"]
    assert log[2][0] == out["configuration"]["finish_configuration"]
    assert log[3] == (out["play"]["keep_alive"], struct.pack(">q", 1234))
    assert log[4] == (out["play"]["teleport_confirm"], buffer.varint(9))
    assert events == ["join", "bye"]
