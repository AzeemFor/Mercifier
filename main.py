import discord
from discord.ext import commands
import os

# Intents are required for member and role management
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="+", intents=intents)

ROLE_ID = 1417875170206552125  # Mercy role ID

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def mercy(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send("❌ Please mention a user: `+mercy @user`")
        return

    role = ctx.guild.get_role(ROLE_ID)
    if role is None:
        await ctx.send("❌ Mercy role not found on this server.")
        return

    try:
        await member.add_roles(role)

        embed = discord.Embed(
            title="Mercified!",
            description=f"{member.mention} HAS BEEN MERCIFIED",
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)
    except discord.Forbidden:
        await ctx.send("❌ I don’t have permission to give that role.")
    except Exception as e:
        await ctx.send(f"⚠️ An error occurred: {e}")

# Run the bot using token stored as an environment variable
bot.run(os.getenv("DISCORD_TOKEN"))