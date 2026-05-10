import aiohttp
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
from random import randint, choice
from keyboards import reply_keyboard

TOKEN = "8719942110:AAEQ-ZFPg0nh0MIOVJ8TriwfG3ny_iyzysw"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# @dp.message()
# async def echo(message: types.Message):
#     await message.answer(message.text)






@dp.message(Command("game"))
async def random_num(message: types.Message):
    number = randint(1, 99)
    await message.answer(f"Рандомное число {number}")
#
# @dp.message(Command("start"))
# async def start_game(message: types.Message):
#     async with aiohttp.ClientSession() as session:
#         async with session.get("https://uselessfacts")

@dp.message(F.text == "Привет")
async def hello(message: types.Message):
    await message.answer("И тебе привет!",
                         reply_markup=reply_keyboard())

# @dp.message(F.text == "Пока")
# async def hello(message: types.Message):
#     await message.answer("И тебе пока!",
#                          reply_markup=reply_keyboard())


# @dp.message(Command("joke"))
# async def random_joke(message: types.Message):
#     joke_list =
#     choice


async def main():
    print("Бот запущен . . .")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())