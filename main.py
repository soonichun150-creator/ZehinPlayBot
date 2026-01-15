import telebot
import os

TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🤖 Ассалому алайкум!\n\n"
        "ЗеҳинПлей ботга хуш келибсиз!\n\n"
        "🧠 Ақлли ўйинлар, савол-жавоб ва бонуслар шу ерда бўлади!\n\n"
        "Бошлаш учун /game деб ёзинг"
    )

@bot.message_handler(commands=['game'])
def game(message):
    bot.send_message(
        message.chat.id,
        "🎮 Савол:\n\n"
        "Қайси рақам доим ҳам тўғри жавоб бўлади?\n\n"
        "A) 1\nB) 2\nC) 0\nD) 10\n\n"
        "Жавобни ҳарф билан юборинг (A, B, C, D)"
    )

@bot.message_handler(func=lambda m: True)
def answer(message):
    if message.text.upper() == "C":
        bot.send_message(message.chat.id, "✅ Тўғри! Жавоб — 0 🎉")
    else:
        bot.send_message(message.chat.id, "❌ Нотўғри. Яна уриниб кўр!")

bot.polling()
