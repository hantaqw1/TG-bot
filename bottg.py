import random
import asyncio
import aiohttp
from aiogram import Bot, types, Dispatcher
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

TOKEN = "8719942110:AAEQ-ZFPg0nh0MIOVJ8TriwfG3ny_iyzysw"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Стартовое меню
@dp.message(Command("start"))
async def start(message: types.Message):
    kb = ReplyKeyboardBuilder()
    kb.button(text="Подбросить монету")
    kb.button(text="Roll")
    await message.answer(
        "Привет! Выбери действие:",
        reply_markup=kb.as_markup(resize_keyboard=True)
    )

# Подбрасывание монеты
@dp.message(lambda m: m.text == "Подбросить монету")
async def coin_flip(message: types.Message):
    result = random.choice(["Орел", "Решка"])
    await message.answer(f"Результат: {result}")

# Кнопка Roll из меню
@dp.message(lambda m: m.text == "Roll")
async def roll_command(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.button(text="Roll", callback_data="roll_number")
    await message.answer(
        "Нажми кнопку, чтобы получить число:",
        reply_markup=kb.as_markup()
    )

# Обработка inline-кнопки Roll
@dp.callback_query(lambda c: c.data == "roll_number")
async def roll_number(callback: types.CallbackQuery):
    number = random.randint(0, 100)
    await callback.message.answer(f"Тебе выпало число: {number}")
    await callback.answer()

# Запуск бота
async def main():
    print("Бот запущен . . .")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

# @dp.message(Command('fact'))
# async def fact(message: types.Message):
#     async with aiohttp.ClientSession() as session:
#         async with session.get('https://uselessfacts.jsph.pl/api/v2/facts/random?language=en') as response:
#             data = await response.json()
#             print(data)
#             await message.answer(data['text'])

# @dp.message(Command('photo'))
# async def photo(message: types.Message):
#     async with (aiohttp.ClientSession() as session):
#         async with session.get('https://api.thecatapi.com/v1/images/search') as response:
#             data = await response.json()
#             print(data)
#             await message.answer_photo(data[0]["url"]

# @dp.message(Command('meme3'))
# async def meme(message: types.Message):
#     async with aiohttp.ClientSession() as session:
#             m = message.text.split(" ")
#             print(m[1])
#             for _ in range(int(m[1])):
#              async with session.get('https://meme-api.com/gimme') as response:
#                 data = await response.json()
#                 await message.answer_photo(data["url"]
#
# @dp.message(Command('dollar_100'))
# async def meme(message: types.Message):
#     async with aiohttp.ClientSession() as session:
#             async with session.get('https://api.exchangerate-api.com/v4/latest/USD') as response:
#                 data = await response.json()
#                 await message.answer(data['text'])
#
# async def main():
#     print('Бот запущен ...')
#     await dp.start_polling(bot)
async def main():
    print("Бот запущен . . .")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


