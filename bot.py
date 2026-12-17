import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Welcome to Sadat Business!\n\n"
        "Choose an option:\n"
        "/services - Our Services\n"
        "/contact - Contact Admin"
    )

@bot.message_handler(commands=['services'])
def services(message):
    bot.send_message(
        message.chat.id,
        "Our Services:\n"
        "1. Account Recovery Support\n"
        "2. Copyright Appeal Support\n"
        "3. Facebook Page Support\n"
        "4. Instagram Marketing\n"
        "5. Website Technical Support"
    )

@bot.message_handler(commands=['contact'])
def contact(message):
    bot.send_message(
        message.chat.id,
        "Contact Sadat Business Admin for assistance."
    )

bot.infinity_polling()
