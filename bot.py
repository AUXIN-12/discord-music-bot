import discord
from discord.ext import commands
import os
from spotify import *
from music import play_song, queue
from help_menu import HelpView

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="+a", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

# ---------- HELP ----------
@bot.command()
async def help(ctx):
    await ctx.send("Help Menu", view=HelpView())

@bot.tree.command(name="help")
async def slash_help(interaction: discord.Interaction):
    await interaction.response.send_message("Help Menu", view=HelpView())

# ---------- VOICE ----------
@bot.command()
async def join(ctx):
    if ctx.author.voice:
        await ctx.author.voice.channel.connect()

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()

# ---------- PLAY ----------
@bot.command()
async def play(ctx, *, query):
    if not ctx.voice_client:
        await ctx.author.voice.channel.connect()
    await play_song(ctx, query)
    await ctx.send(f"🎶 Added to queue: {query}")

# ---------- QUEUE ----------
@bot.command()
async def queue_cmd(ctx):
    if not queue:
        await ctx.send("Queue empty")
    else:
        await ctx.send("\n".join(queue))

# ---------- SPOTIFY ----------
@bot.group()
async def spotify(ctx):
    pass

@spotify.command()
async def login(ctx, url):
    login_user(ctx.author.id, url)
    await ctx.send("✅ Spotify profile saved")

@spotify.command()
async def logout(ctx):
    logout_user(ctx.author.id)
    await ctx.send("❌ Spotify profile removed")

@spotify.command()
async def playlist(ctx, url=None):
    if url:
        tracks = get_playlist_tracks(url)
        for t in tracks:
            await play_song(ctx, t)
        await ctx.send("🎧 Playlist added")
    else:
        playlists = get_user_playlists(ctx.author.id)
        if not playlists:
            await ctx.send("❌ Please login first")
            return
        msg = "**Your Playlists:**\n"
        for i, p in enumerate(playlists, 1):
            msg += f"{i}. {p['name']}\n"
        await ctx.send(msg)

bot.run(os.getenv("DISCORD_TOKEN"))
