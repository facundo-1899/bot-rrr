import discord
from bot_logic import *

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('Consejos para reutilisar,reducir,reciclar'):
        await message.channel.send("Claro algunas cosas que puedes hacer para reducir son no dejar la canilla abierta,comer la comida antes que se pudra,no comprar cosas que no necesitas.Para reutilisar a vasos de plastico usarlo como macetas, camisas rotas usarlas como trapos.Y para reciclar serian tirar la comida en reciclable organico,el plastico en plasticos, y el papel,carton en papel.")
    elif message.content.startswith('Compostaje'):
        await message.channel.send("El compostaje es el proceso de hacer compost en etornos controlando usando desechos organicos")
    elif message.content.startswith('compost'):      
         await message.channel.send("El compost es un abono orgánico natural creado a partir de la descomposición controlada de residuos orgánicos")
    elif message.content.startswith('Como cuidar el agua'):
        await message.channel.send("para cuidar mejor el agua podrias hacer:no dejar la corriente de agua prendida,evitar tirar agua,hacer duchas cortas.")
    elif message.content.startswith('Para que sirve cada tacho de reciclaje'):
        await message.channel.send("El de desechos organicos sirve para hacer compost,ahi van las frutas y verduras que estan podridas.El tacho de papel y carton se llevan a plantas de reciclaje que lo vuelven cajas,periodicos,materiales de embalaje ect,.El tacho de reciclaje va a plantas de seleccion que lo vuelven materia prima")
    else:
        await message.channel.send(message.content)

client.run("")
