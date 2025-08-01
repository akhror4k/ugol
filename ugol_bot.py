from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Ko'mir turlari va narxlari
KOMIR_TURLARI = {
    "Бел алма арешка": {"qop": 1300, "kg": 1200},
    "Бел алма семичка": {"qop": 1300, "kg": 1200}
}

user_data = {}

# GitHub raw video URLs
VIDEO_LINKS = {
    "Арешка": "https://raw.githubusercontent.com/akhror4k/ugol/main/areska.mp4",
    "Семичка": "https://raw.githubusercontent.com/akhror4k/ugol/main/semichka.MP4",
    "Отбор": "https://raw.githubusercontent.com/akhror4k/ugol/main/otbor.mp4",
    "Процесс1": "https://raw.githubusercontent.com/akhror4k/ugol/main/process1.mp4",
    "Процесс2": "https://raw.githubusercontent.com/akhror4k/ugol/main/process2.mp4"
}

# Menyular
asosiy_menyu = ReplyKeyboardMarkup([
    ["🪨 Ko'mir turlari", "📸 Ko'mirni ko'rish"],
    ["🧮 Narx hisoblash", "📞 Bog'lanish"]
], resize_keyboard=True)

orqaga_menyu = ReplyKeyboardMarkup([
    ["🔙 Orqaga"]
], resize_keyboard=True)

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom! IdealCoal botiga xush kelibsiz 👋", reply_markup=asosiy_menyu)

# Xabarlar bilan ishlash
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    chat_id = update.effective_chat.id

    if text == "🔙 Orqaga":
        await update.message.reply_text("Asosiy menyu:", reply_markup=asosiy_menyu)
        return

    elif text == "🪨 Ko'mir turlari":
        message = "📋 Bizda mavjud bo‘lgan ko'mir turlari va narxlari:\n"
        for nomi, narx in KOMIR_TURLARI.items():
            message += f"\n🔹 {nomi} — {narx['qop']} so'm/qop, {narx['kg']} so'm/kg"
        await update.message.reply_text(message, reply_markup=orqaga_menyu)

    elif text == "📸 Ko'mirni ko'rish":
        tugmalar = [["Арешка"], ["Семичка"], ["Отбор"], ["Процесс"], ["🔙 Orqaga"]]
        await update.message.reply_text("Qaysi ko'mirni ko'rmoqchisiz?", reply_markup=ReplyKeyboardMarkup(tugmalar, resize_keyboard=True))

    elif text == "Арешка":
        await context.bot.send_video(chat_id, video=VIDEO_LINKS["Арешка"])
        await update.message.reply_text("Yana ko‘rmoqchimisiz?", reply_markup=orqaga_menyu)

    elif text == "Семичка":
        await context.bot.send_video(chat_id, video=VIDEO_LINKS["Семичка"])
        await update.message.reply_text("Yana ko‘rmoqchimisiz?", reply_markup=orqaga_menyu)

    elif text == "Отбор":
        await context.bot.send_video(chat_id, video=VIDEO_LINKS["Отбор"])
        await update.message.reply_text("Yana ko‘rmoqchimisiz?", reply_markup=orqaga_menyu)

    elif text == "Процесс":
        await context.bot.send_video(chat_id, video=VIDEO_LINKS["Процесс1"])
        await context.bot.send_video(chat_id, video=VIDEO_LINKS["Процесс2"])
        await update.message.reply_text("Yana ko‘rmoqchimisiz?", reply_markup=orqaga_menyu)

    elif text == "🧮 Narx hisoblash":
        user_data[chat_id] = {}
        tugmalar = [[nom] for nom in KOMIR_TURLARI.keys()]
        tugmalar.append(["🔙 Orqaga"])
        await update.message.reply_text("Qaysi ko'mir turini tanlaysiz?", reply_markup=ReplyKeyboardMarkup(tugmalar, resize_keyboard=True))

    elif text in KOMIR_TURLARI:
        user_data[chat_id]["type"] = text
        await update.message.reply_text("O'lchovni tanlang: qop yoki kg?", reply_markup=ReplyKeyboardMarkup([
            ["qop", "kg"], ["🔙 Orqaga"]
        ], resize_keyboard=True))

    elif text in ["qop", "kg"]:
        user_data[chat_id]["unit"] = text
        await update.message.reply_text(f"Nechta {text} kerak?", reply_markup=orqaga_menyu)

    elif text.isdigit() and chat_id in user_data:
        amount = int(text)
        t = user_data[chat_id].get("type")
        u = user_data[chat_id].get("unit")
        if t and u:
            price = KOMIR_TURLARI[t][u] * amount
            await update.message.reply_text(f"💰 Umumiy narx: {price} so'm", reply_markup=orqaga_menyu)

    elif text == "📞 Bog'lanish":
        await update.message.reply_text(
            "📞 Telefon: +99893 477 3515  📞+99899 089 0110 📞+99893 483 6472 📞@ideal_coal\n📍 FARGONA VILOYATI QUVASOY SHAHAR",
            reply_markup=orqaga_menyu
        )

    else:
        await update.message.reply_text("Uzr, tushunmadim. Iltimos, menyudan tanlang 😅", reply_markup=asosiy_menyu)

# Botni ishga tushirish
app = ApplicationBuilder().token("8312103492:AAGDWVWu8DAvpBz6xMTuINmyY2XtEYed28E").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()
