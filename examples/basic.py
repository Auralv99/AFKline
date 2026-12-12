import logging

from AFKline import IdleBot, MinecraftSession

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")

login_data = {
    "name": "PlayerName",
    "id": "0123456789abcdef0123456789abcdef",
    "access_token": "TOKEN_FROM_YOUR_AUTH_TOOL",
}

bot = IdleBot(
    "mc.example.com",
    session=MinecraftSession.from_launcher_data(login_data),
    port=25565,
    version="1.21.4",
)


@bot.on("join")
def joined():
    print("서버에 들어왔습니다")


@bot.on("disconnect")
def disconnected(reason):
    print("끊김:", reason)


bot.run()
