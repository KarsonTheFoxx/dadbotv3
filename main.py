# Dadbot
# Written by KarsonTheFoxx
# A simple discord bot that does a stupid bit

# Imports
from disnake import Status, Activity, ActivityType, Intents, ApplicationInstallTypes
from disnake.ext import commands
from os import environ
from dotenv import load_dotenv
from random import choice
from json import load
from asyncio import run

# Source: https://skelmis.co.nz/cheatsheets/python-logging/#sent-here-from-a-help-forum
import logging
logging.basicConfig(
 format="%(levelname)-7s | %(asctime)s | %(filename)12s:%(funcName)-12s | %(message)s",
 datefmt="%I:%M:%S %p %d/%m/%Y",
 level=logging.DEBUG,
)
gateway_logger = logging.getLogger("disnake.gateway")
gateway_logger.setLevel(logging.WARNING)
client_logger = logging.getLogger("disnake.client")
client_logger.setLevel(logging.WARNING)
http_logger = logging.getLogger("disnake.http")
http_logger.setLevel(logging.WARNING)
# End source

# Bot setup
INTENTS = Intents().default()
INTENTS.message_content = True
INTENTS.dm_messages = True
INTENTS.reactions = True
INTENTS.guilds = True
bot = commands.InteractionBot(intents=INTENTS, command_sync_flags=commands.CommandSyncFlags(sync_commands_debug=True))

@bot.slash_command(name="test", guild_ids=[1484075374399983666], install_types=[ApplicationInstallTypes.guild])
async def test(inter):
    await inter.response.send_message("Test")

async def main(TOKEN:str):
    bot.load_extensions("./plugins")
    await bot.start(TOKEN)

@bot.event
async def on_ready():
    with open("bot_presence.json") as file:
        presences = load(file)
 
    activity = choice(presences["activities"])
    match activity[0]:
        case 0:
            activity_type = ActivityType.playing
        case 1:
            activity_type = ActivityType.watching
 
    await bot.change_presence(activity=Activity(type=activity_type, name=activity[1]))
    print("Ready")

if __name__ == "__main__":
    load_dotenv()
    TOKEN = environ.get("TOKEN")
    run(main(TOKEN))