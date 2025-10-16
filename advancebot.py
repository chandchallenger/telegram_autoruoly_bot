from telebot import TeleBot

BOT_TOKEN = "8365770281:AAE_jX6dny5Upx9pSMHHLlHdzIwei50hzfA"  # Direct token
bot = TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def reply_all(message):
    bot.reply_to(message, "Auto Reply: This is Advance Bot 🤖")

print("Advance Bot is running...")
bot.infinity_polling()
