from urllib import request
import discord
from discord.ext import commands
from discord import app_commands
import colorsys
import os
import asyncio

bot = commands.Bot(command_prefix='.', intents=discord.Intents.all())

def r(texto: str):
    longitud = len(texto)
    for i, letra in enumerate(texto):
        h = 0
        s = 1
        l = 0.3 + (0.7 * (i / max(longitud - 1, 1)))
        r, g, b = colorsys.hls_to_rgb(h, l, s)
        r, g, b = int(r * 255), int(g * 255), int(b * 255)
        print(f"\033[38;2;{r};{g};{b}m{letra}", end='')
    print("\033[0m")

@bot.event
async def on_ready():
    os.system('cls')
    await bot.tree.sync()

    r(f"""      
 ___       __   ________  ________       ___    ___ _______   ________                   
|\  \     |\  \|\   __  \|\   ____\     |\  \  /  /|\  ___ \ |\   __  \              
\ \  \    \ \  \ \  \|\  \ \  \___|_    \ \  \/  / | \   __/|\ \  \|\  \              
 \ \  \  __\ \  \ \   __  \ \_____  \    \ \    / / \ \  \_|/_\ \   _  _\           
  \ \  \|\__\_\  \ \  \ \  \|____|\  \    /     \/   \ \_______\ \  \\  \| 
   \ \____________\ \__\ \__\____\_\  \  /  /\   \    \ \_______|\ \__\\ _\ 
    \|____________|\|__|\|__|\_________\/__/ /\ __\    \|_______|\|__|\|__| 
                            \|_________||__|/ \|__|                          
                                                                                                                                                                                   
                                                                                                                                                                                   
                                                                                     
                                                                                     """)

    r(f' B0t: {bot.user}')
    print()
    r(f' App: https://discord.com/oauth2/authorize?client_id={bot.user.id}&permissions=8&integration_type=0&scope=bot')

@bot.tree.command(name='xo', description='Spamea en todo')
async def spamsexo(interaction: discord.Interaction):
    await interaction.response.send_message('< Spam On >', ephemeral=True)

    embed_spam = discord.Embed(
        title="ㅤㅤ**ㅤㅤㅤㅤㅤㅤ𝕿𝖍𝖊 𝕭𝖊𝖘𝖙 𝕾𝖇𝖔𝖙 𝕴𝖘 𝕳𝖊𝖗𝖊**",
        description="""
ㅤㅤㅤ< < < ** 𝕵𝖔𝖎𝖓 𝕹𝖔𝖜 ** > > >

ㅤㅤㅤㅤㅤㅤ< < < ** 𝖄𝖔𝖚 𝕬𝖗𝖊 𝕴𝖓 𝕸𝖞 𝕱𝖚𝖈𝖐𝖎𝖓𝖌 𝕲𝖆𝖒𝖊** > > >
""",
        color=0x000000
    )

    embed_spam.set_image(
        url="https://i.pinimg.com/originals/78/50/8a/78508a2f53ff910f17e140a79f1026b4.gif"
    )

    for _ in range(5):
        await interaction.followup.send(
            content="discord.gg/e9998XMRn3  /Wasxer Is Here\n\n@everyone",
            embed=embed_spam
        )



bot.run('TU TOKEN')