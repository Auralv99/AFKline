from .session import MinecraftSession, SessionAuthenticationError
from .bot import Disconnected, IdleBot, UnsupportedServer, UnsupportedVersion
from .versions import PROTOCOLS

__version__ = "0.1.0"
__all__ = [
    "IdleBot",
    "MinecraftSession",
    "SessionAuthenticationError",
    "Disconnected",
    "UnsupportedServer",
    "UnsupportedVersion",
    "supported_versions",
]


def supported_versions():
    return [name for entry in PROTOCOLS.values() for name in entry["names"]]
