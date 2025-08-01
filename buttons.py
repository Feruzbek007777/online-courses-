from telebot.types import ReplyKeyboardMarkup, KeyboardButton

def admin():
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = KeyboardButton("Admin panel 🥷🏻")
    markup.add(btn1)
    return markup


def add_buttons():
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = KeyboardButton("Kurs qo'shish ➕")
    btn2 = KeyboardButton("Kurs haqida malumot kiritish ➕ ")
    markup.add(btn1, btn2)
    return markup

def yes_no():
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = KeyboardButton("Ha")
    btn2 = KeyboardButton("Yo'q")
    markup.add(btn1, btn2)
    return markup