import os
import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 👤 3 KİŞİYE ÖZEL SESLER (BURAYA ID'LER GELECEK)
USER_SOUNDS = {
    694603765399158844: "eto.mp3",
    246233516826820608: "gorkem.mp3",
    646895092644446229: "suat.mp3",
}

@bot.event
async def on_ready():
    print("Bot hazır")

@bot.event
async def on_voice_state_update(member, before, after):
    if member.bot:
        return

    if before.channel is None and after.channel is not None:
        channel = after.channel
        try:
            vc = await channel.connect()

            sound_file = USER_SOUNDS.get(member.id, "join.mp3")

            audio = discord.FFmpegPCMAudio(
                executable="ffmpeg.exe",
                source=sound_file
            )
            vc.play(audio)

            while vc.is_playing():
                await asyncio.sleep(0.5)

            await vc.disconnect()
        except Exception as e:
            print(e)

# TOKEN ENV'DEN ALINIYOR
bot.run(os.getenv("DISCORD_TOKEN"))
