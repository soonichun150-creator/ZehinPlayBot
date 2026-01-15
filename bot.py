import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

questions = {
    "2+2": "4",
    "5+3": "8",
    "10-7": "3",
    "6*2": "12",
    "9-5": "4"
}

user_scores = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_scores[user_id] = 0
    await update.message.reply_text(
        "🧠 ZEHIN PLAY BOTга хуш келибсан!\n\n"
        "Мен сенга савол бераман, сен жавоб берасан.\n"
        "Бошлаш учун: /quiz"
    )

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    import random
    question = random.choice(list(questions.keys()))
    context.user_data["answer"] = questions[question]
    await update.message.reply_text(f"❓ Савол:\n{question}")

async def check_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_answer = update.message.text.strip()
    correct_answer = context.user_data.get("answer")

    user_id = update.effective_user.id
    if user_id not in user_scores:
        user_scores[user_id] = 0

    if user_answer == correct_answer:
        user_scores[user_id] += 1
        await update.message.reply_text(
            f"✅ Тўғри!\n🏆 Баллинг: {user_scores[user_id]}\n\n"
            "Яна савол учун: /quiz"
        )
    else:
        await update.message.reply_text(
            f"❌ Нотўғри!\nТўғри жавоб: {correct_answer}\n\n"
            "Яна уриниб кўр: /quiz"
        )

async def score(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    score = user_scores.get(user_id, 0)
    await update.message.reply_text(f"🏆 Сенинг баллинг: {score}")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CommandHandler("score", score))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
