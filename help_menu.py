import discord

class HelpView(discord.ui.View):
    @discord.ui.button(label="🎵 Music", style=discord.ButtonStyle.primary)
    async def music(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(content=
        "**Music Commands**\n"
        "+aplay /join /leave /pause /resume /stop /queue", view=self)

    @discord.ui.button(label="🎧 Spotify", style=discord.ButtonStyle.success)
    async def spotify(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(content=
        "**Spotify Commands**\n"
        "+aspotify login <url>\n"
        "+aspotify logout\n"
        "+aspotify playlist [url]", view=self)
