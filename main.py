import discord
from discord import app_commands
from discord.ext import commands
import os
import webserver

TOKEN = os.environ['token']

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user}")

    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(f"Error while syncing commands: {e}")


@bot.tree.command(
    name="echo",
    description="Sends a message on channel"
)
@app_commands.describe(wiadomosc="Message")
async def echo(interaction: discord.Interaction, wiadomosc: str):

    await interaction.response.defer(ephemeral=True)

    try:
        await interaction.channel.send(wiadomosc)

        await interaction.followup.send(
            "Message sent",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "Unable to send the message due to insufficient permissions",
            ephemeral=True
        )

    except discord.HTTPException:
        await interaction.followup.send(
            "Unable to send the message due to an error",
            ephemeral=True
        )

    except Exception as e:
        print(f"Error: {e}")

        await interaction.followup.send(
            "Unable to send the message",
            ephemeral=True
        )

webserver.keep_alive()
bot.run(TOKEN)
