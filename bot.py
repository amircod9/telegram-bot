from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8305346377:AAHIfy5t-qjGwf9jR6p8UCdFASvaiiA83Kk"

CHANNELS = [-1003287721398, -1002203614792]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✅ تایید عضویت", callback_data="check")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = "سلام 👋\n\nبرای استفاده از ربات باید عضو کانال‌ها بشی."

    await update.message.reply_text(text, reply_markup=reply_markup)

async def check_membership(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id

    not_joined = []

    for channel in CHANNELS:
        member = await context.bot.get_chat_member(channel, user_id)
        if member.status in ["left", "kicked"]:
            not_joined.append(channel)

    if not_joined:
        text = "❌ هنوز عضو همه کانال‌ها نشدی!"
    else:
        text = "✅ عضویت تایید شد!\n\nخوش اومدی 🎉"

    await query.answer()
    await query.edit_message_text(text)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check_membership, pattern="check"))

app.run_polling()
