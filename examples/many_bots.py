import asyncio
import logging

from AFKline import IdleBot, MinecraftSession

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")

login_data_a = {
    "name": "FirstPlayer",
    "id": "0123456789abcdef0123456789abcdef",
    "access_token": "TOKEN_FROM_FIRST_AUTH_TOOL",
}
login_data_b = {
    "name": "SecondPlayer",
    "id": "fedcba9876543210fedcba9876543210",
    "access_token": "TOKEN_FROM_SECOND_AUTH_TOOL",
}


async def main():
    session_a = MinecraftSession.from_launcher_data(login_data_a)
    session_b = MinecraftSession.from_launcher_data(login_data_b)
    bots = [
        IdleBot("server-a.example", session=session_a, version="1.21.4"),
        IdleBot("server-b.example", session=session_b, version="1.21.4"),
    ]
    await asyncio.gather(*(bot.start() for bot in bots))


asyncio.run(main())
