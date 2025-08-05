from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from app.keyboards.reply import main_menu_keyboard

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    text = (
        "👋 Привет! Это твой личный ассистент.\n"
        "Я помогу тебе выбрать услугу и передам заявку нашей команде.\n\n"
        "Нажми «Услуги», чтобы посмотреть, что мы предлагаем, "
        "или выбери действие из меню ниже."
    )
    await message.answer(text, reply_markup=main_menu_keyboard)


@router.callback_query(F.data == "back_to_main")
async def back_to_main_menu(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer()
