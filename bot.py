import os

from dotenv import load_dotenv
from telebot import TeleBot

import texts
from db import Db

load_dotenv()

bot = TeleBot(os.environ.get("TG_TOKEN"))

@bot.message_handler(commands=["help"])
def help_hndl(message):
    bot.send_message(
        message.chat.id,
        texts.help_text(),
    )

@bot.message_handler(commands=["add"])
def add_hdnl(message):
    pair = message.text.split(" ", maxsplit=1)
    if len(pair) != 2:
        bot.send_message(message.chat.id, "Неверная команда")
        return

    elem = pair[1]
    db = Db()
    db.add(message.from_user.id, elem)
    bot.send_message(message.chat.id, texts.success_add())

@bot.message_handler(commands=["list"])
def list_hndl(message):
    db = Db()
    items = db.list_items(message.from_user.id)
    txt = texts.list_txt(items)
    bot.send_message(message.chat.id, txt)

@bot.message_handler(commands=["done"])
def done_hndl(message):
    pair = message.text.split(" ")
    if len(pair) != 2:
        bot.send_message(message.chat.id, "Неверная команда")
        return

    item_id = int(pair[1])
    db = Db()
    db.set_done(item_id)
    bot.send_message(
        message.chat.id,
        texts.success_done()
    )

bot.infinity_polling()