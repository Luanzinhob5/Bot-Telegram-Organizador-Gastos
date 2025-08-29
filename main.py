import os
import telebot
from telebot import types
from dotenv import load_dotenv
from database import BancoDeDados

db = BancoDeDados()

load_dotenv()
 
API_TOKEN = os.getenv('TELEGRAM_API_TOKEN')

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    usuario = msg.from_user
    db.registrar_ou_atualizar_usuario(user_id=usuario.id, primeiro_nome=usuario.first_name, nome_de_usuario=usuario.username )
    bot.reply_to(msg, "Organizador de Gastos\nO que voce deseja fazer:\n/criar_categoria <nome_da_categoria>\n/categoria <categoria> <valor>\n/gastos <mes_da_consulta>")


@bot.message_handler(commands=['criar_categoria'])
def criar_categoria(msg):
    partes = msg.text.split()
    categoria = partes[1]
    # for texto in partes[1:]:
    #     if texto in partes[2:]:
    #         categoria += f'{texto}'
    #     else:
    #         categoria += f'{texto}'
    resposta = db.criar_categoria(nome_da_categoria=categoria, user_id=msg.from_user.id)
    bot.reply_to(msg, resposta)

@bot.message_handler(commands=['categoria'])
def adicionar_valor(msg):
    partes = msg.text.split()
    categoria = partes[1]
    valor = partes[2]



if __name__ == "__main__":
    bot.infinity_polling()
