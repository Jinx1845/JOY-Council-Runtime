"""Laboratory connectivity bootstrap. No production or AI operations."""
import os
import discord
from discord import app_commands

VERSION = "0.1.0-lab"
def required_id(name):
    value = os.environ.get(name, "").strip()
    if not value.isascii() or not value.isdecimal() or not 0 < int(value) < 2**64:
        raise SystemExit(f"Set {name} to the correct Discord numeric ID.")
    return int(value)

def main():
    token = os.environ.get("DISCORD_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set the LABORATORY bot token in DISCORD_TOKEN.")
    guild_id = required_id("LAB_GUILD_ID")
    app_id = required_id("LAB_APPLICATION_ID")
    guild = discord.Object(id=guild_id)

    class Laboratory(discord.Client):
        async def setup_hook(self):
            if self.application_id != app_id:
                raise RuntimeError("Wrong application token; refusing to register commands.")
            synced = await tree.sync(guild=guild)
            print(f"Laboratory {VERSION}: synced {len(synced)} guild commands.", flush=True)

        async def on_ready(self):
            print(f"Laboratory {VERSION}: connected.", flush=True)

    class LabTree(app_commands.CommandTree):
        async def interaction_check(self, interaction):
            if interaction.guild_id != guild_id:
                await interaction.response.send_message("Laboratory only.", ephemeral=True)
                return False
            return True

    intents = discord.Intents.none()
    intents.guilds = True
    client = Laboratory(intents=intents, allowed_mentions=discord.AllowedMentions.none())
    tree = LabTree(client)

    @tree.command(name="ping", description="Check Laboratory connectivity", guild=guild)
    async def ping(interaction: discord.Interaction):
        await interaction.response.send_message("The Alchemist is online. 🧪", ephemeral=True)

    @tree.command(name="council", description="Open the Laboratory status panel", guild=guild)
    async def council(interaction: discord.Interaction):
        embed = discord.Embed(
            title="The Alchemist | Laboratory",
            description="Where madness meets methodology.\n\nConnectivity bootstrap only. Council features are not yet deployed.",
            color=0x663399,
        )
        embed.add_field(name="Environment", value="Laboratory")
        embed.add_field(name="Version", value=VERSION)
        embed.add_field(name="AI", value="Disabled")
        await interaction.response.send_message(embed=embed, ephemeral=True)

    client.run(token)

if __name__ == "__main__":
    main()
