from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from flask import Flask, request
import os

TOKEN = "8702581272:AAHYDkmklZ-fvZPzopLZWmGV2Bge8ulDQMY"
ADMIN_ID = 8243326823

app = Flask(__name__)

bot_app = ApplicationBuilder().token(TOKEN).build()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🚀 خدماتنا", "💼 أعمالنا"],
        ["📞 تواصل معنا", "🤖 Nexus AI"],
    ]

    await update.message.reply_text(
        "مرحبًا بك في Nexus Studio 🚀\n\nاختر من القائمة:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True),
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🚀 خدماتنا":
        await update.message.reply_text(
            "🚀 خدمات Nexus Studio\n\n"
            "• تصميم مواقع احترافية\n"
            "• تطوير بوتات تيليجرام\n"
            "• UI/UX Design\n"
            "• Branding & Identity\n"
            "• AI Solutions"
        )

    elif text == "💼 أعمالنا":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🌐 زيارة الموقع", url="https://nexus-studio2.vercel.app/")]
        ])

        await update.message.reply_text(
            "💼 شاهد أعمالنا:",
            reply_markup=keyboard
        )

    elif text == "📞 تواصل معنا":
        await update.message.reply_text("✉️ أرسل رسالتك وسيتم الرد عليك.")

    elif text == "🤖 Nexus AI":
        await update.message.reply_text("🚀 Nexus AI قيد التطوير.")

    else:
        user = update.effective_user
        username = f"@{user.username}" if user.username else "لا يوجد"

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"📩 رسالة جديدة\n\n👤 {user.full_name}\n🔗 {username}\n🆔 {user.id}\n\n💬 {text}"
        )

        await update.message.reply_text("✅ تم إرسال رسالتك.")


bot_app.add_handler(CommandHandler("start", start))
bot_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))


# Flask webhook
@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"


@app.route(f"/webhook/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), bot_app.bot)
    bot_app.process_update(update)
    return "ok"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)