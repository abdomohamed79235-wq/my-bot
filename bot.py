import telebot

TOKEN = "8314432509:AAFkcEz2q2efvf8R6oHh3rGWimport telebot

TOKEN = "8314432509:AAFkcEz2q2efvf8R6oHh3rGWJJbdQd9CuFI"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "البوت شغال وبيرد عليك 🔥")

print("Bot is running...")
bot.infinity_polling()
