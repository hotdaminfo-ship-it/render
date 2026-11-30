import discord
from discord.ext import commands
import requests
import os
from dotenv import load_dotenv

load_dotenv()

ZAPIER_WEBHOOK_URL = os.getenv("ZAPIER_WEBHOOK_URL")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if bot.user.mentioned_in(message):
        content = message.content.replace(f"<@{bot.user.id}>", "").replace(f"<@!{bot.user.id}>", "").strip()
        
        if content:
            # Get the thread ID and channel ID where the mention happened
            thread_id = message.channel.id if isinstance(message.channel, discord.Thread) else None
            channel_id = message.channel.parent.id if isinstance(message.channel, discord.Thread) else message.channel.id
            
            # Send to Zapier with thread ID and channel ID
            payload = {
                "message_content": content,
                "author": str(message.author),
                "channel": message.channel.name,
                "thread_id": thread_id,
                "channel_id": channel_id
            }
            
            try:
                response = requests.post(ZAPIER_WEBHOOK_URL, json=payload)
                response.raise_for_status()
                print(f"Sent to Zapier: {payload}")
            except requests.exceptions.RequestException as e:
                print(f"Error sending to Zapier: {e}")

bot.run(os.getenv("DISCORD_TOKEN"))
