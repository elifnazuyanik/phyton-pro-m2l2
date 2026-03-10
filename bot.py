import discord
from discord.ext import commands
from config import TOKEN
import os
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

#tamam en kolayından başlayalım. MEMLER

@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
              picture = discord.File(f)
    await ctx.send(file=picture) 

@bot.command()
async def diy(ctx):
    ideas = [
            "Yoğut kutusundan saksı",
            "eski tişörtten kol çantası",
            "boş su şişelerinden lambalar",
            "kullanılmayan kavanozlardan lav lambaları",
            "Eski gazete ve dergileri kullanarak kolaj çalışması yapabilirsin!"
       ]
    await ctx.send(random.choice(ideas)) 
#aklıma gelirse daha yazarım
@bot.command()
async def idea(ctx):
    idea = [
            "Kağıt,plastik ve metalleri ayrıştırarak biriktir",
            "Boşa ışık yakmamaya çalış",
            "Diy eşyalar yapabilirsin! Bunun için '$diy' yazman yeterli!",
            "Atıklarını çöpe değil geri dönüşüm kutularına atmalısın."
            
       ]
    await ctx.send(random.choice(idea)) 

bot.run(TOKEN)