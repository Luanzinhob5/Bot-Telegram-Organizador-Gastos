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
    db.registrar_ou_atualizar_usuario()
    bot.reply_to(msg, "Organizador de Gastos\nO que voce deseja fazer:\n/criar_categoria <nome_da_categoria>\n/categoria <valor_a_adicionar>\n /gastos <mes_da_consulta>")


@bot.message_handler(commands=['criar_categoria'])
def criar_categoria(msg):
    partes = msg.text.split()

    categoria = partes[1]


if __name__ == "__main__":
    bot.infinity_polling()
