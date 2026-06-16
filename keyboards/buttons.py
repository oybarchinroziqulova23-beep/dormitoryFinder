from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# Asosiy menyu
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔍 Qidirish"), KeyboardButton(text="🏠 Barcha uylar")],
        [KeyboardButton(text="🔎 Filtrlash"), KeyboardButton(text="❤️ Sevimlilar")],
        [KeyboardButton(text="📞 Bog'lanish")]
    ],
    resize_keyboard=True
)

# Hududlar
regions_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🏙 Toshkent", callback_data="region_Toshkent")],
    [InlineKeyboardButton(text="🌆 Samarqand", callback_data="region_Samarqand")],
    [InlineKeyboardButton(text="🌇 Buxoro", callback_data="region_Buxoro")],
    [InlineKeyboardButton(text="🌃 Namangan", callback_data="region_Namangan")],
    [InlineKeyboardButton(text="🌉 Andijon", callback_data="region_Andijon")],
    [InlineKeyboardButton(text="📋 Barchasi", callback_data="region_all")]
])

# Narx filtri
price_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💵 500k gacha", callback_data="price_500000")],
    [InlineKeyboardButton(text="💵 500k - 1M", callback_data="price_1000000")],
    [InlineKeyboardButton(text="💵 1M - 2M", callback_data="price_2000000")],
    [InlineKeyboardButton(text="💵 2M dan yuqori", callback_data="price_9999999")]
])

# Xona turi
room_type_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🛏 1 kishilik", callback_data="room_1")],
    [InlineKeyboardButton(text="🛏🛏 2 kishilik", callback_data="room_2")],
    [InlineKeyboardButton(text="🛏🛏🛏 3 kishilik", callback_data="room_3")],
    [InlineKeyboardButton(text="📋 Barchasi", callback_data="room_all")]
])