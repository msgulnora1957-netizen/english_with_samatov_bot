import os
import sqlite3
from aiogram import Bot, Dispatcher, types, executor
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# Tokenni bu yerga qo'ying yoki Render Settings'ga BOT_TOKEN deb kiriting
API_TOKEN = os.getenv('english_with_samatov_bot', '8533475640:AAGsxO50_pDbEllBhq6UEnyTtNTLKEerm4Q')

bot = Bot(token=API_TOKEN, parse_mode="HTML")
dp = Dispatcher(bot)

# Ma'lumotlar bazasini sozlash
conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, xp INTEGER DEFAULT 0)')
conn.commit()

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    # Foydalanuvchini bazaga qo'shish
    cursor.execute('INSERT OR IGNORE INTO users (id) VALUES (?)', (message.from_user.id,))
    conn.commit()
    
    markup = InlineKeyboardMarkup()
    # GitHub Pages linkini keyinroq qo'yamiz
    web_app_url = "https://msgulnora1957-netizen.github.io/EnglishQuizBot/" 
    
    markup.add(InlineKeyboardButton("🚀 Liquid Glass Quiz", web_app=WebAppInfo(url=web_app_url)))
    markup.add(InlineKeyboardButton("🏆 Reyting", callback_data="top"))
    
    await message.answer(f"Salom! <b>English Quiz</b> botiga xush kelibsiz!\nPastdagi tugmani bosing:", reply_markup=markup)

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)