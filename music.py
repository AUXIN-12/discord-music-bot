import discord
from discord.ext import commands
import yt_dlp
import asyncio

YDL_OPTIONS = {'format': 'bestaudio', 'quiet': True}
FFMPEG_OPTIONS = {'options': '-vn'}

queue = []

async def play_next(ctx):
    if queue:
        url = queue.pop(0)
        source = await discord.FFmpegOpusAudio.from_probe(url, **FFMPEG_OPTIONS)
        ctx.voice_client.play(source, after=lambda e: asyncio.run_coroutine_threadsafe(play_next(ctx), ctx.bot.loop))

async def play_song(ctx, search):
    with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
        info = ydl.extract_info(f"ytsearch:{search}", download=False)['entries'][0]
        url = info['url']
        queue.append(url)

    if not ctx.voice_client.is_playing():
        await play_next(ctx)
