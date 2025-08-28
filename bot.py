import telebot

# put your bot token here
BOT_TOKEN = "8018193070:AAGhlxkyrehTplNY90K4cARV7LPviRkerOc"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome to FITSUTRA! 💪🔥")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"You said: {message.text}")

print("Bot is running...")
bot.infinity_polling()
