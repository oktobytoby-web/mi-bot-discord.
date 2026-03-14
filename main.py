import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

# Servidor Flask para que Render no se duerma
app = Flask('')

@app.route('/')
def home():
    return "El bot está encendido"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Configuración del Bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Conectado como {bot.user}')

@bot.command()
async def hola(ctx):
    await ctx.send('¡Hola! El bot está funcionando perfectamente.')

# Arrancar todo
keep_alive()
token = os.environ.get('DISCORD_TOKEN')
bot.run(token)
