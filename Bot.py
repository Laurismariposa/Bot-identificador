import discord
from discord.ext import commands
import os
import random
from bot_logic import gen_pass
from bot_logic import get_dog_image_url
from bot_logic import get_fox_image_url
from red import identificador
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix="$",intents=intents)

 
@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    # 1. Crear el Embed
    embed = discord.Embed(
        title="👋 ¡Hola! Soy tu bot personalizado.",
        description="Gracias por saludar. ¡Usa `$help` para ver mis comandos!",
        color=discord.Color.blue()
    )
    # 2. Agregar información opcional
    embed.add_field(name="Mi Prefijo", value="`$`", inline=True)
    # 3. Solución: Usar .display_avatar.url para obtener siempre una URL válida
    embed.set_footer(
        text=f"Solicitado por {ctx.author.name}", 
        icon_url=ctx.author.display_avatar.url # ¡CAMBIO CLAVE AQUÍ!
    )
    
    # 4. Enviar el Embed
    await ctx.send(embed=embed)

@bot.command()
async def bye(ctx):
    await ctx.send("Goodbye🥲")

@bot.command()
async def password (ctx, numbers:int):
    await ctx.send(gen_pass(numbers))


@bot.command()
async def repeat(ctx, times: int, *, content='repeating...'): # <-- CAMBIO CLAVE AQUÍ: Se añade el *
    """Repite un mensaje varias veces. Uso: $repeat <número> [mensaje]"""

    # Si el usuario no proporciona un mensaje, se usa el valor por defecto.
    if not content:
        content = 'repeating...'

    # Se asegura que el número no sea demasiado grande para evitar spam
    if times > 10:
        await ctx.send(f"⚠️ El número de repeticiones es demasiado alto ({times}). Lo limitaré a **10**.")
        times = 10
    
    if times <= 0:
        await ctx.send("El número de repeticiones debe ser positivo.")
        return

    # Bucle de repetición
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def mem(ctx):
    with open('Image/Meme1.jpeg','rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
        # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command()
async def meme_aleatorio(ctx):
    memealet = random.choice(os.listdir("Image"))
    with open(f'Image/{memealet}','rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
        # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command('dog')
async def dog(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

@bot.command()
async def fox(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_fox_image_url()
    await ctx.send(image_url)




@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./Image/{file_name}")
            await ctx.send("Archivo guardado correctamente")
    else:
        await ctx.send("No se ha encontrado ningún archivo adjunto en el mensaje")



@bot.command()
async def diferenciar(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./Image/{file_name}")
            await ctx.send(identificador(f"./Image/{file_name}"))
    else:
        await ctx.send("No se ha encontrado ningún archivo adjunto en el mensaje")




bot.run("MTQzNTQwMzUyMjA5ODIwNDczMg.GdaJE_.M-Q3bYHzr45vIk-q7DLplwu7TnLY3QK-3Tqri4")