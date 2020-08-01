from discord.utils import get

# Bot objects listen for commands on the channels they can "see" and react to them by 
# calling the function with the same name

bot = commands.Bot(command_prefix='!')

# Here we register the below function with the bot Bot
# We also specify that we want to pass information about the message containing the command
# This is how we identify the author
@bot.command(pass_context=True) 
# The command is named MSG
# The `, *, payload` means take everything after the command and put it in one big string
async def MSG(ctx, *, payload):   
    # get will return the role if the author has it.  Otherwise, it will return None
    if get(ctx.message.author.roles, id="345897570268086277"): 
        for member in ctx.message.server.members:
            await bot.send_message(member, payload)

bot.run('NzM4Njg3MDUxNDE0ODk2NzAw.XyPh7Q.KgVsXv-Pfzz3LDnMtNg5afmvXtg')
import discord
from discord.ext import commands
 
bot = commands.Bot(command_prefix = "al!")
 
class BotData:
    def __init__(self):
        self.welcome_channel = None
        self.goodbye_channel = None
 
        self.reaction_role = None
        self.reaction_message = None
 
botdata = BotData()
@bot.event
async def on_ready():
    print("Your bot is ready.")
 
 
@bot.command()
async def dm_all(ctx, *, args=None):
    if args != None:
        members = ctx.guild.members
        for member in members:
            try:
                await member.send(args)
                print("'" + args + "' sent to: " + member.name)
 
            except:
                print("Couldn't send '" + args + "' to: " + member.name)
 
    else:
        await ctx.channel.send("A message was not provided.")
 
bot.run ("NzM4Njg3MDUxNDE0ODk2NzAw.XyPh7Q.KgVsXv-Pfzz3LDnMtNg5afmvXtg")
