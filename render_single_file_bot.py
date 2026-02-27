
import os
import threading
from flask import Flask
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ===============================
# اقرأ التوكن من Environment Variable
# ===============================
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("⚠️ لازم تضيف BOT_TOKEN في Environment Variables على Render")

# ===============================
# جزء Flask (عشان Render يفضل صاحي)
# ===============================
app_flask = Flask(__name__)

@app_flask.route("/")
def home():
    return "Bot is running ✅"

def run_web():
    app_flask.run(host="0.0.0.0", port=10000)

# ===============================
# جزء البوت
# ===============================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["👋 اختبار"]]
    await update.message.reply_text(
        "البوت شغال 24 ساعة على Render 🚀",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

def run_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot is running...")
    app.run_polling()

# ===============================
# تشغيل الاثنين معاً
# ===============================
if __name__ == "__main__":
    t1 = threading.Thread(target=run_web)
    t1.start()
    run_bot()
