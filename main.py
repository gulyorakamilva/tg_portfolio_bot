import telebot
from telebot import types
import os
from dotenv import load_dotenv

load_dotenv() 

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
	text = "Assalomu aleykum, meni portfolio botimga xush kelibsiz😁❤️"
	keyboard = types.ReplyKeyboardMarkup()
	btn1 = types.KeyboardButton('About me')
	keyboard.add(btn1)
	btn2 = types.KeyboardButton('Contact')
	keyboard.add(btn2)		
	btn4 = types.KeyboardButton('Skills')
	keyboard.add(btn4)
	btn3 = types.KeyboardButton('Projects')
	keyboard.add(btn3)
	bot.send_message(message.chat.id, text, reply_markup=keyboard)

@bot.message_handler(func=lambda message:message.text == "About me")
def about_me(message):
    bot.send_message(message.chat.id, "Men Komilova Gulyora. \n Men 16 yoshdaman va dasturchilikka qiziqaman. \n Hozirda Python dasturlash tilini o'rganmoqdaman. \n Kelajakda web dasturchi bo'lishни	 xohlayman.dasturl;ash tilini o`rganyapman.")

@bot.message_handler(func=lambda message:message.text == "Contact")
def contact(message):
    kyboard = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton(text="Telegram", url="https://t.me/gulyora_komilova")
    btn2 = types.InlineKeyboardButton(text="Instagram", url="https://www.instagram.com/the_23.o9/")
    btn3 = types.InlineKeyboardButton(text="GitHub", url="https://github.com/gulyorakamilva")
    kyboard.add(btn1, btn2)
    btn4 = types.InlineKeyboardButton(text="LinkedIn", url="https://www.linkedin.com/in/gulyora-komilova-9b1a2525b/")
    kyboard.add(btn3, btn4)
    bot.send_message(message.chat.id, "Men bilan bog`lanish uchun quyidagi tugmalardan foydalaning 👇.", reply_markup=kyboard)


@bot.message_handler(func=lambda message:message.text == "Skills")
def skills(message):
	bot.send_message(message.chat.id, "Python dasturlash tilini o`rganmoqdaman. \n Web dasturlashga qiziqaman. \n Kelajakda web dasturchi bo`lishни xohlayman.")

@bot.message_handler(func=lambda message: message.text == "Projects")
def projects(message):
    text = (
        "*Loyihalarim*\n"
        "- Krilldan lotinga lotindan krillga o`tkazuvchi "
        "[bot](https://github.com/gulyorakamilva/cyrillic_to_latin_bot)\n"
        "- Tibbiy yordam xizmati "
        "[website](https://github.com/gulyorakamilva/medical-assistance)\n"
    )

    bot.send_message(
        message.chat.id,
        text,
        parse_mode='Markdown'
    )

bot.infinity_polling()