import asyncio
import logging


from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message


from config import TOCEN


bot = Bot(token=TOCEN)
dp = Dispatcher()



@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Hi")

@dp.message(Command('help'))
async def grt_help(message: Message):
    await message.answer("it /help")

@dp.message(F.text == "hi")
async def hi(message: Message):
    await message.answer("Hiiiii")

@dp.message(F.photo)
async def get_ph(message: Message):
    await message.answer(f"ID photo: {message.photo[-1].file_id}")

@dp.message(Command("get_photo"))
async def give_ph(message: Message):
    await message.answer_photo(photo="AgACAgIAAxkBAANMaS3tSzuEIMjfJoKz5wSwxAYyTCYAArkLaxuPRnBJTPfjKiOi6NABAAMCAAN5AAM2BA",
                               caption="its photo")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())