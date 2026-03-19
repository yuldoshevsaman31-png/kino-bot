import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler

# 1. Bot tokeningiz
TOKEN = "8759681688:AAFQ-earMSvtxIYPsfMW7BluKzn1Ed-T_M0"

# 2. Majburiy obuna kanali ID-si (Qarshi ish emas)
REQUIRED_CHANNEL = -1002340298425

# 3. Kinolar bazasi
MOVIES = {
    "101": "🎬 101-kino tayyor!\n\nTomosha qilish uchun bosing:\n🔗 https://t.me/onlayin_ish001/189",
    "102": "🎬 102-kino tayyor!\n\nTomosha qilish uchun bosing:\n🔗 https://t.me/onlayin_ish001/191"
}

async def is_subscribed(user_id, context):
    try:
        member = await context.bot.get_chat_member(chat_id=REQUIRED_CHANNEL, user_id=user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyb = [["🎬 Kinolar ruyxati"], ["ℹ️ Biz haqimizda"]]
    markup = ReplyKeyboardMarkup(keyb, resize_keyboard=True)
    uid = update.effective_user.id
    if await is_subscribed(uid, context):
        await update.message.reply_text("✅ Xush kelibsiz! Kino kodini yuboring:", reply_markup=markup)
    else:
        await update.message.reply_text("❌ Kanalga obuna buling: @onlayin_ish001", reply_markup=markup)

async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    txt = update.message.text
    if not await is_subscribed(uid, context):
        await update.message.reply_text("Iltimos, avval kanalga obuna buling!")
        return
    if txt == "🎬 Kinolar ruyxati":
        msg = "📂 Mavjud kinolar:\n"
        for c in MOVIES.keys():
            msg += f"🔹 Kod: {c}\n"
        await update.message.reply_text(msg)
    elif txt == "ℹ️ Biz haqimizda":
        await update.message.reply_text("KinoBot v1.0\nAdmin: @qarshi_admin")
    elif txt in MOVIES:
        await update.message.reply_text(MOVIES[txt])
    else:
        if txt not in ["🎬 Kinolar ruyxati", "ℹ️ Biz haqimizda"]:
            await update.message.reply_text("❌ Bunday kodli kino topilmadi.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_msg))
    app.run_polling()
