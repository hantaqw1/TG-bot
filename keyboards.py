


from aiogram.types import (ReplyKeyboardMarkup,
                           KeyboardButton)


def reply_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"),
             KeyboardButton(text="Пока"),
             KeyboardButton()]],
        resize_keyboard=True

    )
    return keyboard