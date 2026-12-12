# AFKline

[![PyPI version](https://img.shields.io/pypi/v/afkline)](https://pypi.org/project/afkline/)
[![Python versions](https://img.shields.io/pypi/pyversions/afkline)](https://pypi.org/project/afkline/)
[![License](https://img.shields.io/github/license/Auralv99/AFKline)](LICENSE)

AFKline is a lightweight Python client for maintaining Minecraft Java Edition server connections. It handles the protocol traffic required to stay connected without loading or simulating the world.

AFKline is intentionally smaller in scope than a general-purpose bot framework. It does not expose world, entity, inventory, movement, or chat APIs.

## Features

- Protocol data from Minecraft Java Edition 1.12.2 through 26.1
- Online-mode encryption and Minecraft session validation
- Keep-alive, teleport confirmation, configuration, and resource-pack responses
- Automatic reconnect with exponential backoff
- Synchronous and `asyncio` interfaces
- No world, chunk, or entity state

## Requirements

- Python 3.9 or later
- An authenticated Minecraft Java Edition session
- An online-mode Minecraft Java server

AFKline does not provide Microsoft sign-in, token acquisition, or token refresh. Obtain a session from a launcher or authentication tool you trust. Offline-mode servers are not supported.

## Install

```bash
python -m pip install AFKline
```

## Quick start

Pass the `name`, `id`, and `access_token` fields from an authenticated Minecraft session:

```python
from AFKline import IdleBot, MinecraftSession

login_data = {
    "name": "PlayerName",
    "id": "0123456789abcdef0123456789abcdef",
    "access_token": "TOKEN_FROM_YOUR_AUTH_TOOL",
}

bot = IdleBot(
    "mc.example.com",
    session=MinecraftSession.from_launcher_data(login_data),
    version="1.21.4",
)


@bot.on("join")
def on_join():
    print("Connected")


@bot.on("disconnect")
def on_disconnect(reason):
    print(f"Disconnected: {reason}")


bot.run()
```

The values above are placeholders; the example will not authenticate until you provide a valid session. Do not commit access tokens or put them in source control. Tokens can expire, and AFKline does not refresh them.

You can also construct a session directly:

```python
session = MinecraftSession(
    username="PlayerName",
    uuid="01234567-89ab-cdef-0123-456789abcdef",
    access_token=token_from_your_auth_tool,
)
```

For example, the result returned by [`minecraft-launcher-lib`'s `complete_login()`](https://minecraft-launcher-lib.readthedocs.io/en/stable/tutorial/microsoft_login.html) contains these fields.

## Multiple connections

Run multiple bots on the same `asyncio` event loop. Each connection needs its own valid session, and server/account connection limits still apply.

```python
import asyncio

from AFKline import IdleBot, MinecraftSession

session_a = MinecraftSession.from_launcher_data(login_data_a)
session_b = MinecraftSession.from_launcher_data(login_data_b)


async def main():
    bots = [
        IdleBot("server-a.example", session=session_a, version="1.21.4"),
        IdleBot("server-b.example", session=session_b, version="1.21.4"),
    ]
    await asyncio.gather(*(bot.start() for bot in bots))


asyncio.run(main())
```

Use `bot.run()` in a synchronous application or `await bot.start()` when an event loop is already running. Call `bot.stop()` to close a running connection.

## Configuration

```python
bot = IdleBot(
    host="mc.example.com",
    session=session,
    port=25565,
    version=None,
    view_distance=2,
    reconnect=True,
    reconnect_delay=5,
    max_reconnect_delay=60,
)
```

| Option | Default | Description |
| --- | --- | --- |
| `host` | Required | Server hostname or IP address |
| `session` | Required | An authenticated `MinecraftSession` |
| `port` | `25565` | Server port |
| `version` | `None` | Minecraft version; `None` detects the protocol on first connection |
| `view_distance` | `2` | View distance sent in client settings |
| `reconnect` | `True` | Reconnect after an unexpected disconnect |
| `reconnect_delay` | `5` | Initial reconnect delay, in seconds |
| `max_reconnect_delay` | `60` | Maximum reconnect delay, in seconds |

When version detection is enabled, AFKline reuses the detected protocol on reconnect. The reconnect delay doubles after each failed attempt up to `max_reconnect_delay`. An offline-mode server raises `UnsupportedServer` instead of entering a reconnect loop.

## Events

| Event | Arguments | When it fires |
| --- | --- | --- |
| `join` | None | The client reaches the play state |
| `disconnect` | `reason` | A connection ends |
| `reconnect` | `delay` | Before the next reconnect attempt |

Both regular and `async` callbacks are supported.

## Scope and compatibility

AFKline only maintains a server connection. It does not support movement, chat, combat, inventory, respawning, or world interaction. Its protocol table covers versions from 1.12.2 through 26.1; server implementations and plugins may still behave differently, so test against your target server.

Use the library in accordance with the server's rules and the account's connection limits.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Protocol data is generated from [PrismarineJS/minecraft-data](https://github.com/PrismarineJS/minecraft-data):

```bash
python scripts/generate_versions.py
```

## Releases

AFKline publishes GitHub releases to PyPI using PyPI Trusted Publishing; no long-lived PyPI API token is stored in GitHub.

1. On PyPI, add a pending publisher for the `Auralv99/AFKline` repository, workflow file `.github/workflows/publish.yml`, and environment `pypi`.
2. Push a version tag such as `v0.1.0` and create a GitHub release for that tag.
3. The release workflow builds and validates the source distribution and wheel, then publishes them to PyPI.

Each version can only be uploaded to PyPI once. Update the version in `pyproject.toml` and `AFKline/__init__.py` before creating a release.

## License

AFKline is distributed under the MIT License. Minecraft is a trademark of Mojang Studios. AFKline is an independent project and is not affiliated with or endorsed by Mojang or Microsoft.
