# Imports
from disnake_plugins import Plugin
from disnake import Embed, Color, CommandInteraction, ui, ButtonStyle, MessageInteraction, File
from disnake.ext import commands
from json import load, dump

plugin = Plugin()



class SendRawButton(ui.Button):
    def __init(self):
        super().__init__(style=ButtonStyle.primary, label="Send raw JSON")
    
    async def callback(self, inter:MessageInteraction):
        await inter.response.send_message(content="The attached file is the guild config, this file may contain offensive material as it contains a list of banned words", file=File("./guild_configs/{str(inter.guild.id)}.json"))

# Command to toggle the bots joke on/off
@plugin.slash_command(name="toggle", description="Toggles the auto reply for your messages")
@commands.cooldown(rate=1, per=10, type=commands.BucketType.user)
async def toggle_joke_user(inter:CommandInteraction):
    embed = Embed()
    # Reads the ignore list
    file = open("ignored_ids.txt", "r")
    ignored_ids = file.read()
    file.close()
    # If user in ignore list: remove, else: add to ignore list
    if str(inter.author.id) in ignored_ids:
        ignored_ids.replace(str(inter.author.id), "")
        embed.title = "Dadbotv3 autoreply turned off"
        embed.description = "You won't recieve replies from DadBot until you turn this back on"
        embed.color = Color.green()

    else:
        ignored_ids += f"\n{str(inter.author.id)}"
        file = open("ignored_ids.txt", "w")
        file.write(ignored_ids)
        file.close()
        embed.title = "DadbotV3 autoreply enabled"
        embed.description = "You will now recieve replies from Dadbot"
        embed.color = Color.green()
    # Confirm to the user that the operation succeeded
    await inter.response.send_message(embed=embed)

# Error handler
@toggle_joke_user.error
async def on_toggle_global_error(inter, error):
    if isinstance(error, commands.CommandOnCooldown):
        embed = Embed(title="Command on cooldown", description=f"Retry after {round(error.retry_after, 2)} seconds")
        embed.color = Color.red()

    else:
        embed = Embed(title="Unchecked error", description="An unchecked error has occured, please check the console")
        print(error, error.traceback)
    
    await inter.response.send_message(embed=embed)

@plugin.slash_command(name="info", guild_ids=[1484075374399983666])
@commands.cooldown(rate=5, per=25, type=commands.BucketType.channel)
async def info(inter:CommandInteraction, category=commands.Param(choices=["General", "Guild", "User", "Commands", "Bot"], default="General")):
    category = category.lower()
    embed = Embed()

    match category:
        case "general":
            embed.title = "General info info"
            embed.description = "This bot was created as an update to an existing version of it. Updated features include\n- All configuration commands\n- Chatter feature"
            embed.color = Color.random()
        case "guild":
            if not inter.author.id == inter.channel.id:
                with open(f"./guild_configs/{str(inter.guild.id)}.json", "r") as file:
                    guild_config = load(file)
                
                embed.title = "Guild information"
                embed.description = f"Guild stats:\n- Members {inter.guild.member_count}\n- Non bot members: {len([member for member in inter.guild.members if member.bot == False])}\n- Guild Owner: {inter.guild.owner.name} ({inter.guild.owner.id})"
                embed.add_field(name="Times chattered", value=guild_config["times-chattered"], inline=True)
                embed.add_field(name="Times joked", value=guild_config["times-joked"])
                embed.add_field(name="Guild chatter enabled", value=guild_config["chatter-enabled"], inline=False)
                embed.add_field(name="Guild joke enabled", value=guild_config["joke-enabled"])
                embed.add_field(name="Number of blocked words", value=len(guild_config["blocked-words"]))
                embed.add_field(name="Number of blocked channels", value=len(guild_config["blocked-channels"]))

                view = ui.View()
                view.add_item(SendRawButton())

                await inter.response.send_message(embed=embed, view=view)
                return
            else:
                await inter.response.send_message("You cannot view a guild config in private channels")
        case "user":
            embed.title= "User information"
            embed.description = ""

# Plugin setup
setup, teardown = plugin.create_extension_handlers()