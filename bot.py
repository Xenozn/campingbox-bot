import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True  # Obligatoire pour lire les messages
bot = commands.Bot(command_prefix="!!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Connecté en tant que {bot.user}")

@bot.command(name="somme", help="Calcule la somme de deux nombres")
async def somme(ctx, val1: int, val2: int):
    reponse = f"{val1} + {val2} = {val1 + val2}"
    await ctx.reply(reponse)

# Nouvelle commande pour lister les commandes disponibles
@bot.command(name="aide")
async def aide(ctx):
    embed = discord.Embed(
        title="📜 Liste des commandes",
        description="Voici les commandes disponibles :",
        color=discord.Color.blue()
    )
    for command in bot.commands:
        embed.add_field(
            name=f"!{command.name}",
            value=command.help or "Aucune description",
            inline=False
        )
    await ctx.send(embed=embed)

# Détection du message "!" seul
@bot.event
async def on_message(message):
    if message.author == bot.user:  # Évite que le bot se réponde à lui-même
        return

    # Si l'utilisateur tape juste "!", on affiche l'aide
    if message.content == "!":
        await help(message)  # Appelle la commande help

    await bot.process_commands(message)  # Important pour que les commandes fonctionnent

bot.run(TOKEN)
