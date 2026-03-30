import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
load_dotenv()
# Sets up the bot
intents = discord.Intents.default()
bot = commands.Bot(command_prefix='!', intents=intents)

# This runs when the bot turns on
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    try:
        # Syncs the / command to Discord
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

# Your /4thdown command
@bot.tree.command(name="4thdown", description="Shows our 4th down rules")
async def fourth_down(interaction: discord.Interaction):
    
    # PUT YOUR RULES HERE! 
    # Use \n to create new lines. 
    rules_text = (
        "**🏈 Official Overtime Regs League 4th Down Rules:**\n"
        "1. 4th & 2 Anywhere\n"
        "2. 4th & 4 or less past the 50\n"
        "3. Anytime down 17+ or more points\n"
        "4. 4th & 6 or less when losing in 2nd half by more than 3 (Redzone Only."
    )
    
    await interaction.response.send_message(rules_text)

# Your /leagueinfo command
@bot.tree.command(name="leagueinfo", description="Shows the league name and password to join")
async def league_info(interaction: discord.Interaction):
    
    
    
    info_text = (
        "**🎮 Madden League Join Info:**\n"
        f"**League Name:** {LEAGUE_NAME\n"
        f"**Password:** {LEAGUE_PASSWORD}"
    )
    
    await interaction.response.send_message(info_text)

# Paste your token between the quotes below
bot.run('DISCORD_TOKEN')
