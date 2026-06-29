import telebot

TOKEN = "ВСТАВ_ТОКЕН_СЮДИ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🚖 Таксопарк бот запущен!")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, "📩 Отчёт принят")

bot.polling()
