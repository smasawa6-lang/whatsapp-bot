import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ البوت شغال 24 ساعة\nارسل /getnum عشان رقم واتساب")

async def getnum(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📱 الرقم: +9665xxxxxxxx")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("getnum", getnum))
print("البوت شغال...")
app.run_polling()