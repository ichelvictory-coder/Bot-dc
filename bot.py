import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            await attachment.save(f"./{file_name}")
            await ctx.send("Gambar sudah disimpan")
            class_name, conf_score = get_class("./keras_model.h5", "labels.txt", f"./{file_name}")
            await ctx.send(f"Class           : {class_name}")
            await ctx.send(f"Confidence Score: {conf_score}")
    else:
        await ctx.send("Kamu belum upload gambar")    

bot.run("")
