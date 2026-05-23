from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "YOUR_BOT_TOKEN_HERE"

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    text = """
👋 Assalomu alaykum!

Men Sherzod Karimboyevning portfolio botiman 🤖

📌 Ma'lumotlar:
👤 Ism: Sherzod
👤 Familiya: Karimboyev
🎂 Yosh: 14
💻 Qiziqishi: IT yo'nalishi
⚽ Mashg'uloti: Sport bilan shug'ullanish

Kerakli tugmani tanlang 👇
"""
    buttons = [
        ["📖 Men haqimda"],
        ["💻 Qiziqishim"],
        ["⚽ Sport"],
        ["📞 Aloqa"]
    ]

    keyboard = ReplyKeyboardMarkup(
        buttons,
        resize_keyboard=True
    )

    await update.message.reply_text(text, reply_markup=keyboard)

# Tugmalar uchun javoblar
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    msg = update.message.text

    if msg == "📖 Men haqimda":
        await update.message.reply_text(
            "👤 Men Sherzod Karimboyevman.\n"
            "🎂 Yoshim 14 da.\n"
            "🚀 Kelajakda kuchli dasturchi bo‘lishni xohlayman!"
        )

    elif msg == "💻 Qiziqishim":
        await update.message.reply_text(
            "💻 Men IT va dasturlashga juda qiziqaman.\n"
            "🌐 Web saytlar va botlar yaratishni o‘rganmoqdaman."
        )

    elif msg == "⚽ Sport":
        await update.message.reply_text(
            "⚽ Bo‘sh vaqtimda sport bilan shug‘ullanaman.\n"
            "💪 Sport sog‘lom va kuchli bo‘lishga yordam beradi."
        )

    elif msg == "📞 Aloqa":
        await update.message.reply_text(
            "📱 Telegram: @username\n"
            "📧 Email: example@gmail.com"
        )

    else:
        await update.message.reply_text(
            "😊 Xabaringiz uchun rahmat!\n"
            "Men hali oddiy portfolio botman 🤖"
        )

# Botni ishga tushirish
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, message_handler))

print("Bot ishga tushdi...")

app.run_polling()