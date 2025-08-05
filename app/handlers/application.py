# import os
# import asyncio
# import logging
# from aiogram import Router, F, Bot
# from aiogram.types import Message, CallbackQuery
# from aiogram.fsm.context import FSMContext
# from aiogram.exceptions import TelegramAPIError
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.states.application import ApplicationStates
# from app.keyboards.inline import get_choose_service_keyboard, SERVICE_NAMES
# from app.database.requests import add_application

# router = Router()


# @router.message(F.text == "✍️ Оставить заявку")
# @router.callback_query(F.data == "start_application")
# async def start_application(event: Message | CallbackQuery, state: FSMContext):
#     if isinstance(event, CallbackQuery):
#         await event.answer()
#         message = event.message
#     else:
#         message = event

#     await message.answer(
#         "Какая услуга вас интересует?",
#         reply_markup=get_choose_service_keyboard()
#     )
#     await state.set_state(ApplicationStates.choosing_service)


# @router.callback_query(ApplicationStates.choosing_service, F.data.startswith("form_service_"))
# async def get_service(callback: CallbackQuery, state: FSMContext):
#     service_key = callback.data.split("_")[-1]
#     service_name = SERVICE_NAMES.get(service_key, "Неизвестная услуга")

#     await state.update_data(service=service_name)
#     await callback.message.edit_text("Отлично! Как я могу к вам обращаться? (Напишите ваше имя)")
#     await state.set_state(ApplicationStates.getting_name)
#     await callback.answer()


# @router.message(ApplicationStates.getting_name)
# async def get_name(message: Message, state: FSMContext):
#     await state.update_data(name=message.text)
#     user_data = await state.get_data()
#     name = user_data['name']

#     await message.answer(
#         f"Приятно познакомиться, {name}!\n\nОставьте ваш номер телефона, чтобы мы могли связаться с вами."
#     )
#     await state.set_state(ApplicationStates.getting_phone)


# @router.message(ApplicationStates.getting_phone)
# async def get_phone(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
#     await state.update_data(phone=message.text)
#     user_data = await state.get_data()

#     await add_application(
#         session,
#         user_data=user_data,
#         user_id=message.from_user.id,
#         username=message.from_user.username
#     )

#     user_message = (
#         "Спасибо! Ваша заявка принята. Мы скоро с вами свяжемся.\n\n"
#         "<b>Данные заявки:</b>\n"
#         f"<b>Услуга:</b> {user_data['service']}\n"
#         f"<b>Имя:</b> {user_data['name']}\n"
#         f"<b>Телефон:</b> {user_data['phone']}"
#     )
#     await message.answer(user_message, parse_mode="HTML")

#     admin_id = os.getenv("ADMIN_ID")
#     admin_message = (
#         "🔔 <b>Новая заявка!</b>\n\n"
#         f"<b>Услуга:</b> {user_data['service']}\n"
#         f"<b>Имя:</b> {user_data['name']}\n"
#         f"<b>Телефон:</b> {user_data['phone']}\n"
#         f"<b>Username:</b> @{message.from_user.username if message.from_user.username else 'не указан'}"
#     )

#     max_retries = 4
#     for i in range(max_retries):
#         try:
#             await bot.send_message(chat_id=admin_id, text=admin_message, parse_mode="HTML")
#             break
#         except TelegramAPIError as e:
#             if i < max_retries - 1:
#                 delay = 2 ** i
#                 logging.warning(
#                     f"Ошибка отправки админу: {e}. Попытка {i+1}/{max_retries}. Повтор через {delay} сек.")
#                 await asyncio.sleep(delay)
#             else:
#                 logging.error(
#                     f"Не удалось отправить сообщение админу после {max_retries} попыток: {e}")

#     await state.clear()

# import os
# import asyncio
# import logging
# from aiogram import Router, F, Bot
# from aiogram.types import Message, CallbackQuery
# from aiogram.fsm.context import FSMContext
# from aiogram.exceptions import TelegramAPIError
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.states.application import ApplicationStates
# # Заменяем импорт словарей подуслуг на один объединенный
# from app.keyboards.inline import get_choose_service_keyboard, SERVICE_NAMES, ALL_SUB_SERVICES
# from app.database.requests import add_application

# router = Router()

# # ... (код start_application_form не изменился) ...


# @router.message(F.text == "✍️ Оставить заявку")
# @router.callback_query(F.data == "start_application")
# async def start_application_form(event: Message | CallbackQuery, state: FSMContext):
#     if isinstance(event, CallbackQuery):
#         await event.answer()
#         message = event.message
#     else:
#         message = event

#     await message.answer(
#         "Какая услуга вас интересует?",
#         reply_markup=get_choose_service_keyboard()
#     )
#     await state.set_state(ApplicationStates.choosing_service)


# # МОДИФИЦИРОВАННЫЙ ОБРАБОТЧИК: Использует объединенный словарь
# @router.callback_query(ApplicationStates.choosing_service, F.data.startswith("form_service_"))
# @router.callback_query(F.data.startswith("sub_service_"))
# async def get_service(callback: CallbackQuery, state: FSMContext):
#     service_name = ""
#     # Определяем, была нажата кнопка основной услуги или подуслуги
#     if callback.data.startswith("form_service_"):
#         service_key = callback.data.split("_")[-1]
#         service_name = SERVICE_NAMES.get(service_key, "Неизвестная услуга")
#     elif callback.data.startswith("sub_service_"):
#         service_key = callback.data.split("_")[-1]
#         # Используем объединенный словарь для поиска
#         service_name = ALL_SUB_SERVICES.get(service_key, "Неизвестная услуга")

#     await state.update_data(service=service_name)

#     message_text = "Отлично! Как я могу к вам обращаться? (Напишите ваше имя)"
#     if isinstance(callback.message.reply_markup, object):
#         await callback.message.edit_text(message_text)
#     else:
#         await callback.message.answer(message_text)

#     await state.set_state(ApplicationStates.getting_name)
#     await callback.answer()

# # ... (Остальной код в файле get_name и get_phone не изменился) ...


# @router.message(ApplicationStates.getting_name)
# async def get_name(message: Message, state: FSMContext):
#     await state.update_data(name=message.text)
#     user_data = await state.get_data()
#     name = user_data['name']

#     await message.answer(
#         f"Приятно познакомиться, {name}!\n\nОставьте ваш номер телефона, чтобы мы могли связаться с вами."
#     )
#     await state.set_state(ApplicationStates.getting_phone)


# @router.message(ApplicationStates.getting_phone)
# async def get_phone(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
#     await state.update_data(phone=message.text)
#     user_data = await state.get_data()

#     await add_application(
#         session,
#         user_data=user_data,
#         user_id=message.from_user.id,
#         username=message.from_user.username
#     )

#     user_message = (
#         "Спасибо! Ваша заявка принята. Мы скоро с вами свяжемся.\n\n"
#         "<b>Данные заявки:</b>\n"
#         f"<b>Услуга:</b> {user_data['service']}\n"
#         f"<b>Имя:</b> {user_data['name']}\n"
#         f"<b>Телефон:</b> {user_data['phone']}"
#     )
#     await message.answer(user_message, parse_mode="HTML")

#     admin_id = os.getenv("ADMIN_ID")
#     admin_message = (
#         "🔔 <b>Новая заявка!</b>\n\n"
#         f"<b>Услуга:</b> {user_data['service']}\n"
#         f"<b>Имя:</b> {user_data['name']}\n"
#         f"<b>Телефон:</b> {user_data['phone']}\n"
#         f"<b>Username:</b> @{message.from_user.username if message.from_user.username else 'не указан'}"
#     )

#     max_retries = 4
#     for i in range(max_retries):
#         try:
#             await bot.send_message(chat_id=admin_id, text=admin_message, parse_mode="HTML")
#             break
#         except TelegramAPIError as e:
#             if i < max_retries - 1:
#                 delay = 2 ** i
#                 logging.warning(
#                     f"Ошибка отправки админу: {e}. Попытка {i+1}/{max_retries}. Повтор через {delay} сек.")
#                 await asyncio.sleep(delay)
#             else:
#                 logging.error(
#                     f"Не удалось отправить сообщение админу после {max_retries} попыток.")

#     await state.clear()

import os
import re
import asyncio
import logging
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramAPIError
from sqlalchemy.ext.asyncio import AsyncSession

from app.states.application import ApplicationStates
from app.keyboards.inline import SERVICE_NAMES, ALL_SUB_SERVICES, get_choose_service_keyboard
from app.database.requests import add_application

router = Router()

# --- ПОТОК: Заявка из главного меню или меню услуг ---

# 1. Срабатывает на кнопку "Оставить заявку" (оба типа)


# Ловит кнопку из главного меню
@router.message(F.text == "✍️ Оставить заявку")
# Ловит кнопку из меню услуг
@router.callback_query(F.data == "start_application")
async def start_application_from_menu(event: Message | CallbackQuery, state: FSMContext):
    message_text = "Какая услуга вас интересует? Пожалуйста, выберите из списка:"

    if isinstance(event, CallbackQuery):
        # Если это колбэк, редактируем сообщение
        await event.answer()
        await event.message.edit_text(
            message_text,
            reply_markup=get_choose_service_keyboard()
        )
    else:
        # Если это текстовое сообщение, отправляем новое
        await event.answer(
            message_text,
            reply_markup=get_choose_service_keyboard()
        )

    await state.set_state(ApplicationStates.choosing_service)

# 2. Срабатывает после выбора основной услуги из списка


@router.callback_query(ApplicationStates.choosing_service, F.data.startswith("form_service_"))
async def service_chosen_from_menu(callback: CallbackQuery, state: FSMContext):
    service_key = callback.data.split("_")[-1]
    service_name = SERVICE_NAMES.get(service_key, "Неизвестная услуга")

    await state.update_data(service=service_name)

    await callback.message.edit_text("Отлично! Как я могу к вам обращаться? (Напишите ваше имя)")
    await state.set_state(ApplicationStates.getting_name)
    await callback.answer()


# --- ПОТОК: Заявка после просмотра описания ---

# Срабатывает на кнопку "Оставить заявку по этой услуге"
@router.callback_query(F.data.startswith("apply_"))
async def start_form_after_description(callback: CallbackQuery, state: FSMContext):
    service_key = callback.data.split("_")[-1]
    service_name = ALL_SUB_SERVICES.get(service_key, "Неизвестная услуга")

    await state.update_data(service=service_name)

    await callback.message.edit_text("Отлично! Как я могу к вам обращаться? (Напишите ваше имя)")
    await state.set_state(ApplicationStates.getting_name)
    await callback.answer()


# --- ОБЩИЕ ШАГИ: Сбор имени и телефона (с валидацией) ---

@router.message(ApplicationStates.getting_name)
async def get_name(message: Message, state: FSMContext):
    if not message.text or not re.match(r"^[а-яА-Яa-zA-Z\s\-]+$", message.text) or len(message.text) < 2:
        await message.answer("Пожалуйста, введите корректное имя (только буквы, пробелы, дефисы).")
        return

    await state.update_data(name=message.text)
    user_data = await state.get_data()
    name = user_data['name']

    await message.answer(
        f"Приятно познакомиться, {name}!\n\nОставьте ваш номер телефона, чтобы мы могли связаться с вами."
    )
    await state.set_state(ApplicationStates.getting_phone)


@router.message(ApplicationStates.getting_phone)
async def get_phone(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
    if not message.text or not re.match(r"^\+?[0-9\s\-\(\)]{7,15}$", message.text):
        await message.answer("Пожалуйста, введите корректный номер телефона.")
        return

    await state.update_data(phone=message.text)
    user_data = await state.get_data()

    await add_application(
        session,
        user_data=user_data,
        user_id=message.from_user.id,
        username=message.from_user.username
    )

    user_message = (
        "Спасибо! Ваша заявка принята. Мы скоро с вами свяжемся.\n\n"
        "<b>Данные заявки:</b>\n"
        f"<b>Услуга:</b> {user_data['service']}\n"
        f"<b>Имя:</b> {user_data['name']}\n"
        f"<b>Телефон:</b> {user_data['phone']}"
    )
    await message.answer(user_message, parse_mode="HTML")

    admin_id = os.getenv("ADMIN_ID")
    admin_message = (
        "🔔 <b>Новая заявка!</b>\n\n"
        f"<b>Услуга:</b> {user_data['service']}\n"
        f"<b>Имя:</b> {user_data['name']}\n"
        f"<b>Телефон:</b> {user_data['phone']}\n"
        f"<b>Username:</b> @{message.from_user.username if message.from_user.username else 'не указан'}"
    )

    max_retries = 4
    for i in range(max_retries):
        try:
            await bot.send_message(chat_id=admin_id, text=admin_message, parse_mode="HTML")
            break
        except TelegramAPIError as e:
            if i < max_retries - 1:
                delay = 2 ** i
                logging.warning(
                    f"Ошибка отправки админу: {e}. Попытка {i+1}/{max_retries}. Повтор через {delay} сек.")
                await asyncio.sleep(delay)
            else:
                logging.error(
                    f"Не удалось отправить сообщение админу после {max_retries} попыток.")

    await state.clear()
