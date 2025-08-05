from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📚 Услуги")],
        [KeyboardButton(text="✍️ Оставить заявку")],
    ],
    resize_keyboard=True
)
