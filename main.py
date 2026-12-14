from itertools import cycle
import discord
from discord import app_commands
from discord.ext import commands

# Change these values directly in the script
CHANNELS_TO_DELETE = 10
CHANNELS_TO_CREATE = 6
CHANNEL_NAMES = [
    "general-chat",
    "bot-logs",
    "announcements",
]

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.tree.command(
    name="reset_channels",
    description="Delete up to a set number of server channels, then create channels using 3 repeating names",
)
@app_commands.default_permissions(manage_channels=True)
async def reset_channels(interaction: discord.Interaction):
    if interaction.guild is None:
        await interaction.response.send_message("Run this inside a server.", ephemeral=True)
        return

    if CHANNELS_TO_DELETE < 0 or CHANNELS_TO_CREATE < 0:
        await interaction.response.send_message(
            "CHANNELS_TO_DELETE and CHANNELS_TO_CREATE must be 0 or greater.",
            ephemeral=True,
        )
        return

    if not CHANNEL_NAMES:
        await interaction.response.send_message(
            "CHANNEL_NAMES in the script cannot be empty.",
            ephemeral=True,
        )
        return

    await interaction.response.defer(ephemeral=True)

    # 1. Delete up to CHANNELS_TO_DELETE channels in the guild
    targets = list(interaction.guild.channels)[:CHANNELS_TO_DELETE]

    deleted_count = 0
    for channel in targets:
        try:
            await channel.delete(reason=f"Deleted by {interaction.user} via /reset_channels")
            deleted_count += 1
        except (discord.Forbidden, discord.HTTPException):
            pass

    # 2. Create CHANNELS_TO_CREATE text channels using the 3 repeating names
    name_cycle = cycle(CHANNEL_NAMES)
    created_count = 0

    for _ in range(CHANNELS_TO_CREATE):
        next_name = next(name_cycle)
        try:
            await interaction.guild.create_text_channel(
                name=next_name,
                reason=f"Created by {interaction.user} via /reset_channels",
            )
            created_count += 1
        except (discord.Forbidden, discord.HTTPException):
            pass
            await interaction.followup.send(
                f"Deleted {deleted_count} channel(s), and created {created_count} of {CHANNELS_TO_CREATE} channel(s).",
                ephemeral=True,
            )
            bot.run("MTU4MjEwNTYyNDA4MTM0MjU0Ng.GXer30.nUcCEm7EVyqR6lrzw6d1nHZBYcsg0ICZPpOqVM")
