from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import aiosqlite

DB_PATH = "dormitory.db"
router = Router()

# Sayt linki (keyinchalik o'zgartirasiz)
WEBSITE_URL = "https://dormitory-finder.uz"

class Registration(StatesGroup):
    phone = State()

# /start
@router.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    # Avval tekshiramiz — ro'yxatdan o'tganmi?
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            "SELECT * FROM users WHERE telegram_id = ?",
            (message.from_user.id,)
        )
        user = await cursor.fetchone()

    if user:
        # Allaqachon ro'yxatdan o'tgan
        await message.answer(
            f"👋 Qaytib keldingiz, <b>{message.from_user.first_name}</b>!\n\n"
            f"🌐 Uylarni qidirish uchun saytimizga o'ting:\n"
            f"👉 {WEBSITE_URL}",
            parse_mode="HTML"
        )
    else:
        # Yangi foydalanuvchi — telefon so'raymiz
        phone_kb = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="📱 Telefon raqamni ulashish", request_contact=True)]
            ],
            resize_keyboard=True,
            one_time_keyboard=True
        )
        await message.answer(
            f"👋 Salom, <b>{message.from_user.first_name}</b>!\n\n"
            "🏠 <b>Dormitory Finder</b> ga xush kelibsiz!\n\n"
            "Davom etish uchun telefon raqamingizni ulashing 👇",
            reply_markup=phone_kb,
            parse_mode="HTML"
        )
        await state.set_state(Registration.phone)

# Telefon raqam qabul qilish
@router.message(Registration.phone, F.contact)
async def phone_handler(message: Message, state: FSMContext):
    phone = message.contact.phone_number

    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (telegram_id, full_name, phone) VALUES (?, ?, ?)",
            (message.from_user.id, message.from_user.full_name, phone)
        )
        await db.commit()

    await state.clear()

    await message.answer(
        "✅ <b>Muvaffaqiyatli ro'yxatdan o'tdingiz!</b>\n\n"
        f"🌐 Endi uylarni qidirish uchun saytimizga o'ting:\n"
        f"👉 {WEBSITE_URL}",
        reply_markup=ReplyKeyboardRemove(),
        parse_mode="HTML"
    )

# Telefon o'rniga matn yozsa
@router.message(Registration.phone)
async def wrong_phone_handler(message: Message):
    phone_kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Telefon raqamni ulashish", request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    await message.answer(
        "⚠️ Iltimos, tugmani bosib telefon raqamingizni ulashing!",
        reply_markup=phone_kb
    )