from telebot import TeleBot
from telebot.types import Message
from buttons import admin, add_buttons, yes_no
from database import Database
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8253129569:AAF6aI8t_i_5LY7UNDvae54tZ0kHT0DPSgk"

bot = TeleBot(TOKEN)
db = Database()

@bot.message_handler(commands=["start"])
def start(message : Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Assalomu aleykum {full_name} botimizga xush kelibsiz !",
                     reply_markup=admin())

@bot.message_handler(regexp="Admin panel 🥷🏻")
def reaction_to_text(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id,"Kerakli tugmani tanlang :",
                         reply_markup=add_buttons())


@bot.message_handler(regexp="Kurs qo'shish ➕")
def reaction_course(message : Message):
    chat_id = message.chat.id
    msg = bot.send_message(chat_id, "Kurs nomini kiriting : ")
    bot.register_next_step_handler(msg, insertcourse)


def insertcourse(message: Message):
    chat_id = message.chat.id
    course_name = message.text
    db.insert_courses(course_name)
    bot.send_message(chat_id, "Kurs muvaffaqiyatli saqlandi",
                     reply_markup=yes_no())

    @bot.message_handler(func=lambda message : message.text in ["Ha", "Yo'q"])
    def again_course(message: Message) :
        chat_id = message.chat.id
        if message.text == "Ha" :
            msg = bot.send_message(chat_id, "Yangi kurs nomini kiriting:")
            bot.register_next_step_handler(msg, insertcourse)
        else :
            bot.send_message(chat_id, "Bosh menyu", reply_markup=admin())


    def yana_kurs(message: Message) :
        course_name = message.text
        message.chat.course_name = course_name
        msg = bot.send_message(message.chat.id, f"{course_name} kursi uchun ma'lumot kiriting:")
        bot.register_next_step_handler(msg, save_info, course_name)

    def save_info(message: Message, course_name) :
        info_text = message.text
        db.insert_course_info(course_name, info_text)
        bot.send_message(message.chat.id, "Ma'lumot saqlandi ✅", reply_markup=admin())

    @bot.message_handler(regexp="Kurs haqida malumot kiritish ➕")
    def choose_course(message: Message) :
        chat_id = message.chat.id
        courses = db.select_courses()
        if not courses :
            bot.send_message(chat_id, "Hali kurslar mavjud emas.")
            return

        markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
        for course in courses :
            markup.add(KeyboardButton(course[1]))  # course[1] = course_name
        bot.send_message(chat_id, "Qaysi kursga ma'lumot kiritmoqchisiz?", reply_markup=markup)
        bot.register_next_step_handler(message, yana_kurs)


if __name__ == "__main__":
    db.create_table_courses()
    db.create_table_info()
    bot.infinity_polling()
