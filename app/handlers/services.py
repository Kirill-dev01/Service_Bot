# from aiogram import Router, F
# from aiogram.types import Message
# from app.keyboards.inline import get_services_keyboard

# router = Router()


# @router.message(F.text == "📚 Услуги")
# async def show_services(message: Message):
#     await message.answer(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# from aiogram import Router, F
# from aiogram.types import Message, CallbackQuery
# # Добавляем импорт новых клавиатур
# from app.keyboards.inline import (
#     get_services_keyboard,
#     get_dev_options_keyboard,
#     get_support_options_keyboard,
#     get_consult_options_keyboard
# )

# router = Router()

# # Этот обработчик показывает главный список услуг


# @router.message(F.text == "📚 Услуги")
# async def show_services(message: Message):
#     await message.answer(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# # Обработчик для кнопки "Разработка Telegram-ботов под ключ"


# @router.callback_query(F.data == "service_dev")
# async def show_dev_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в разработке:",
#         reply_markup=get_dev_options_keyboard()
#     )

# # НОВЫЙ ОБРАБОТЧИК: для кнопки "Сопровождение и доработка ботов"


# @router.callback_query(F.data == "service_support")
# async def show_support_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в сопровождении:",
#         reply_markup=get_support_options_keyboard()
#     )

# # НОВЫЙ ОБРАБОТЧИК: для кнопки "Консультации и проектирование"


# @router.callback_query(F.data == "service_consult")
# async def show_consult_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в консультациях:",
#         reply_markup=get_consult_options_keyboard()
#     )

# # Для кнопки "Назад к услугам"


# @router.callback_query(F.data == "back_to_services")
# async def back_to_services(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# from aiogram import Router, F
# from aiogram.types import Message, CallbackQuery
# from aiogram.fsm.context import FSMContext
# from app.states.application import ApplicationStates

# # Добавляем импорт новой клавиатуры
# from app.keyboards.inline import (
#     get_services_keyboard,
#     get_dev_options_keyboard,
#     get_mini_app_options_keyboard,  # <-- Импорт
#     get_support_options_keyboard,
#     get_consult_options_keyboard,
#     SERVICE_NAMES
# )

# router = Router()

# # Этот обработчик показывает главный список услуг


# @router.message(F.text == "📚 Услуги")
# async def show_services(message: Message):
#     await message.answer(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# # Обработчик для кнопки "Разработка Telegram-ботов под ключ"


# @router.callback_query(F.data == "service_dev")
# async def show_dev_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в разработке:",
#         reply_markup=get_dev_options_keyboard()
#     )

# # ОБНОВЛЕННЫЙ ОБРАБОТЧИК: для кнопки "Создание Mini Apps"


# @router.callback_query(F.data == "service_mini_app")
# async def show_mini_app_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в Mini Apps:",
#         reply_markup=get_mini_app_options_keyboard()
#     )

# # Обработчик для кнопки "Сопровождение и доработка ботов"


# @router.callback_query(F.data == "service_support")
# async def show_support_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в сопровождении:",
#         reply_markup=get_support_options_keyboard()
#     )

# # Обработчик для кнопки "Консультации и проектирование"


# @router.callback_query(F.data == "service_consult")
# async def show_consult_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в консультациях:",
#         reply_markup=get_consult_options_keyboard()
#     )

# # Для кнопки "Назад к услугам"


# @router.callback_query(F.data == "back_to_services")
# async def back_to_services(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# from aiogram import Router, F
# from aiogram.types import Message, CallbackQuery

# from app.keyboards.inline import (
#     get_services_keyboard,
#     get_dev_options_keyboard,
#     get_mini_app_options_keyboard,
#     get_support_options_keyboard,
#     get_consult_options_keyboard,
#     get_description_keyboard,  # <-- Импорт
#     SERVICE_DESCRIPTIONS,  # <-- Импорт
#     ALL_SUB_SERVICES  # <-- Импорт
# )

# router = Router()

# # Этот обработчик показывает главный список услуг


# @router.message(F.text == "📚 Услуги")
# async def show_services(message: Message):
#     await message.answer(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

# # --- Обработчики для основных услуг (показывают подменю) ---


# @router.callback_query(F.data == "service_dev")
# async def show_dev_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в разработке:",
#         reply_markup=get_dev_options_keyboard()
#     )


# @router.callback_query(F.data == "service_mini_app")
# async def show_mini_app_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в Mini Apps:",
#         reply_markup=get_mini_app_options_keyboard()
#     )


# @router.callback_query(F.data == "service_support")
# async def show_support_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в сопровождении:",
#         reply_markup=get_support_options_keyboard()
#     )


# @router.callback_query(F.data == "service_consult")
# async def show_consult_options(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Отлично! Уточните, что именно вас интересует в консультациях:",
#         reply_markup=get_consult_options_keyboard()
#     )

# # --- НОВЫЙ ОБРАБОТЧИК: Показывает описание при выборе подуслуги ---


# @router.callback_query(F.data.startswith("sub_service_"))
# async def show_service_description(callback: CallbackQuery):
#     sub_service_key = callback.data.split("_")[-1]

#     # Получаем название и описание услуги
#     service_title = ALL_SUB_SERVICES.get(sub_service_key)
#     service_description = SERVICE_DESCRIPTIONS.get(
#         sub_service_key, "Описание для этой услуги скоро появится.")

#     # Формируем текст сообщения
#     text = f"<b>{service_title}</b>\n\n{service_description}"

#     await callback.answer()
#     await callback.message.edit_text(
#         text,
#         parse_mode="HTML",
#         reply_markup=get_description_keyboard(sub_service_key)
#     )


# # Для кнопки "Назад к услугам"
# @router.callback_query(F.data == "back_to_services")
# async def back_to_services(callback: CallbackQuery):
#     await callback.answer()
#     await callback.message.edit_text(
#         "Вот наши основные направления:",
#         reply_markup=get_services_keyboard()
#     )

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from app.keyboards.inline import (
    get_services_keyboard,
    get_dev_options_keyboard,
    get_mini_app_options_keyboard,
    get_support_options_keyboard,
    get_consult_options_keyboard,
    get_description_keyboard,
    SERVICE_DESCRIPTIONS,
    ALL_SUB_SERVICES
)

router = Router()

# Этот обработчик показывает главный список услуг


@router.message(F.text == "📚 Услуги")
async def show_services(message: Message):
    await message.answer(
        "Вот наши основные направления:",
        reply_markup=get_services_keyboard()
    )

# --- Обработчики для основных услуг (показывают подменю) ---


@router.callback_query(F.data == "service_dev")
async def show_dev_options(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Отлично! Уточните, что именно вас интересует в разработке:",
        reply_markup=get_dev_options_keyboard()
    )


@router.callback_query(F.data == "service_mini_app")
async def show_mini_app_options(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Отлично! Уточните, что именно вас интересует в Mini Apps:",
        reply_markup=get_mini_app_options_keyboard()
    )


@router.callback_query(F.data == "service_support")
async def show_support_options(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Отлично! Уточните, что именно вас интересует в сопровождении:",
        reply_markup=get_support_options_keyboard()
    )


@router.callback_query(F.data == "service_consult")
async def show_consult_options(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Отлично! Уточните, что именно вас интересует в консультациях:",
        reply_markup=get_consult_options_keyboard()
    )

# --- Обработчик для подуслуг (показывает описание) ---


@router.callback_query(F.data.startswith("sub_service_"))
async def show_service_description(callback: CallbackQuery):
    sub_service_key = callback.data.split("_")[-1]

    service_title = ALL_SUB_SERVICES.get(sub_service_key)
    service_description = SERVICE_DESCRIPTIONS.get(
        sub_service_key, "Описание для этой услуги скоро появится.")

    text = f"<b>{service_title}</b>\n\n{service_description}"

    await callback.answer()
    await callback.message.edit_text(
        text,
        parse_mode="HTML",
        reply_markup=get_description_keyboard(sub_service_key)
    )

# --- Обработчики для навигации "Назад" ---

# Для кнопки "Назад к услугам" из подменю


@router.callback_query(F.data == "back_to_services")
async def back_to_services(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "Вот наши основные направления:",
        reply_markup=get_services_keyboard()
    )

# НОВЫЙ ОБРАБОТЧИК: для кнопки "Назад к подуслугам" из описания


@router.callback_query(F.data.startswith("back_to_main_service_"))
async def back_to_submenu(callback: CallbackQuery):
    main_service_key = callback.data.split("_")[-1]

    # В зависимости от ключа, показываем нужное подменю
    if main_service_key == "dev":
        await show_dev_options(callback)
    elif main_service_key == "mini_app":
        await show_mini_app_options(callback)
    elif main_service_key == "support":
        await show_support_options(callback)
    elif main_service_key == "consult":
        await show_consult_options(callback)
    else:
        # На случай непредвиденной ошибки, возвращаем в главное меню
        await back_to_services(callback)
