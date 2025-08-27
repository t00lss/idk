import discord
from discord.ext import commands
import os
from flask import Flask
import threading
import random

# -----------------------
# Keep Bot Running (Glitch/Render)
# -----------------------
app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

threading.Thread(target=run).start()

# -----------------------
# Bot Setup
# -----------------------
TOKEN = os.environ.get("TOKEN")  # Put your token in .env
intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# -----------------------
# Events
# -----------------------
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)

# -----------------------
# Commands
# -----------------------
@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
async def coinflip(ctx):
    await ctx.send("🪙 " + random.choice(["Heads", "Tails"]))

@bot.command()
async def dice(ctx):
    await ctx.send(f"🎲 {random.randint(1,6)}")

@bot.command()
async def joinvc(ctx):
    if ctx.author.voice and ctx.author.voice.channel:
        vc = await ctx.author.voice.channel.connect()
        await ctx.send(f"✅ Joined VC: {ctx.author.voice.channel.name}")
    else:
        await ctx.send("⚠️ You must be in a VC.")

@bot.command()
async def leavevc(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("✅ Left VC.")
    else:
        await ctx.send("⚠️ Not in a VC.")

# -----------------------
# Run Bot
# -----------------------
bot.run(TOKEN)
