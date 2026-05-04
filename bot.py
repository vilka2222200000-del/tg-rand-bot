import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("BOT_TOKEN")

async def rand(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        a = int(context.args[0])
        b = int(context.args[1])
        count = int(context.args[2])

        if count > 20:
            await update.message.reply_text("😈 Слишком много... максимум 20")
            return

        numbers = [random.randint(a, b) for _ in range(count)]

        text = "😈 <b>ДЬЯВОЛЬСКИЙ РАНДОМ</b> 👅\n\n"
        text += f"Диапазон: {a} — {b}\n"
        text += f"Количество: {count}\n\n"
        text += "🎲 Результат:\n"

        for i, num in enumerate(numbers, 1):
            text += f"{i}. 🔥 {num}\n"

        await update.message.reply_text(text, parse_mode="HTML")

    except:
        await update.message.reply_text(
            "👅 Используй так:\n"
            "/rand 1 100 5"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("rand", rand))

app.run_polling()