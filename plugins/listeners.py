# Event listeners
# Imports
from disnake_plugins import Plugin
from disnake import Message, Guild, Embed, Color
import json
from os import remove
# Plugin setup
plugin = Plugin()

# Listens for all messages in channels visible to the bot
@plugin.listener("on_message")
async def on_message(message:Message):
    # Checks if "im" is in the message
    content = message.content.lower().replace("'", "").replace("`", "").replace(".", " ")
    if "im" in content  and message.author.bot == False:
        content = [word for word in content.split(" ")]
        ignore = open("ignore_ids.txt").read()
        # Opens the guild config if message is in a guild
        if message.guild:
            with open(f"guild_configs/{str(message.guild.id)}.json") as file:
                guild_config = json.load(file)
        else:
            guild_config = {"joke-enabled": True, "blocked-channels": [], "blocked-words": []}
        # Checks if the user or the guild has the bot reply disabled and sends message if it's enabled
        if not (message.channel.id in guild_config["blocked-channels"]) and not (str(message.author.id) in ignore) and (guild_config["joke-enabled"]):
            reply = content[content.index("im")+1]
            if reply not in guild_config["blocked-words"]:
                await message.reply(f"Hi {reply}, I'm dad!")


@plugin.listener("on_guild_join")
async def on_bot_join(guild:Guild):
    with open(f"./guild_configs/{str(guild.id)}.json", "x") as file:
        json.dump({"joke-enabled":True, "chatter-enabled":True, "blocked-channels":[], "blocked-words":[]}, file)
    
    embed = Embed(title="Welcome to DadbotV3", description="This bot is a \"for fun\" project written by KarsonTheFoxx. I'll auto reply to \"im\" with the classic dad joke \"hi *, I'm dad\". This and my chatter can be disabled independently with slash commands, each person can also individually disable my reply", color=Color.random())
    embed.set_footer(text="A guild config has been auto generated when I joined, this file will be removed as soon as you kick me. You may request this data at any point with /info guild")

    for channel in guild.channels:
        try:
            await channel.send(embed=embed)
            break
        except Exception:
            pass

@plugin.listener("on_guild_remove")
async def on_guild_remove(guild:Guild):
    remove(f"./guild_configs/{str(guild.id)}.json")

setup, teardown = plugin.create_extension_handlers()