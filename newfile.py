import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8863975996:AAFm3MYL7l-whJNXB0OtGbzYnVsRAaHi108"
bot = Bot(token=TOKEN)
dp = Dispatcher()
menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="🎮 شروع بازی"), KeyboardButton(text="👛 کیف پول")], [KeyboardButton(text="👤 پروفایل"), KeyboardButton(text="ℹ️ راهنما")]], resize_keyboard=True)

dp.message.register(lambda m: m.answer("سلام داداش! 🎮 به Active VaSeTeh خوش اومدی!", reply_markup=menu), CommandStart())
dp.message.register(lambda m: m.answer("💰 کیف پول آزمایشی: 1000 میوپوینت"), lambda m: m.text == "👛 کیف پول")
dp.message.register(lambda m: m.answer("🎲 بازی چندنفره رو به‌زودی اضافه می‌کنیم!"), lambda m: m.text == "🎮 شروع بازی")
dp.message.register(lambda m: m.answer("👤 پروفایل آزمایشی شما"), lambda m: m.text == "👤 پروفایل")
dp.message.register(lambda m: m.answer("ℹ️ تمام امتیازها آزمایشی‌اند و ارزش پولی ندارند."), lambda m: m.text == "ℹ️ راهنما")

async def main():
    await dp.start_polling(bot)

asyncio.run(main())