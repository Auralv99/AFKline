import hashlib
import json
import urllib.error
import urllib.request
from uuid import UUID


class SessionAuthenticationError(Exception):
    pass


class MinecraftSession:
    __slots__ = ("username", "uuid", "access_token")

    def __init__(self, username, uuid, access_token):
        if not isinstance(username, str) or not username:
            raise ValueError("username must be a non-empty string")
        if not isinstance(access_token, str) or not access_token:
            raise ValueError("access_token must be a non-empty string")
        try:
            player_uuid = UUID(str(uuid))
        except (ValueError, TypeError, AttributeError) as error:
            raise ValueError("uuid must be a valid Minecraft profile UUID") from error

        self.username = username
        self.uuid = player_uuid
        self.access_token = access_token

    @classmethod
    def from_launcher_data(cls, data):
        try:
            return cls(data["name"], data["id"], data["access_token"])
        except (KeyError, TypeError) as error:
            raise ValueError("launcher data must include name, id, and access_token") from error


def _server_hash(server_id, public_key, shared_secret):
    digest = hashlib.sha1(server_id.encode("ascii") + shared_secret + public_key).digest()
    value = int.from_bytes(digest, "big", signed=True)
    return format(value, "x")


def join_server(session, server_id, public_key, shared_secret):
    request = urllib.request.Request(
        "https://sessionserver.mojang.com/session/minecraft/join",
        data=json.dumps({
            "accessToken": session.access_token,
            "selectedProfile": session.uuid.hex,
            "serverId": _server_hash(server_id, public_key, shared_secret),
        }).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=15):
            pass
    except urllib.error.HTTPError as error:
        raise SessionAuthenticationError(
            f"Minecraft session validation failed (HTTP {error.code})"
        ) from error
