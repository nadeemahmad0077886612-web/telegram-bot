from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "1747285733:AAHINEoqbLoHPd7WbXUdTWNfrR0fqbe9oQk"

CHANNEL_LINK = "https://t.me/techhelperr"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = "🔥 Welcome Bro!\nJoin our channel 👇"

    keyboard = [
        [InlineKeyboardButton("📢 Subscribe", url=CHANNEL_LINK)]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(text, reply_markup=reply_markup)


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.run_polling()


if __name__ == "__main__":
    main()
