# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import InlineKeyboardButton

# SERVICE_NAMES = {
#     "dev": "Разработка Telegram-ботов под ключ",
#     "mini_app": "Создание Mini Apps",
#     "support": "Сопровождение и доработка ботов",
#     "consult": "Консультации и проектирование"
# }


# def get_services_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"service_{key}"))
#     builder.row(InlineKeyboardButton(text="✍️ Оставить заявку",
#                 callback_data="start_application"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад в меню", callback_data="back_to_main"))
#     return builder.as_markup()


# def get_choose_service_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"form_service_{key}"))
#     return builder.as_markup()

# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import InlineKeyboardButton

# # Основные услуги
# SERVICE_NAMES = {
#     "dev": "Разработка Telegram-ботов под ключ",
#     "mini_app": "Создание Mini Apps",
#     "support": "Сопровождение и доработка ботов",
#     "consult": "Консультации и проектирование"
# }

# # Подуслуги для разработки
# DEV_SUB_SERVICES = {
#     "automation": "Автоматизация заявок, рассылок, FAQ, квизов",
#     "funnels": "Воронки, формы, CRM-интеграции"
# }

# # НОВЫЙ СЛОВАРЬ: Подуслуги для сопровождения
# SUPPORT_SUB_SERVICES = {
#     "support_existing": "Поддержка существующих решений",
#     "refactoring": "Рефакторинг, добавление новых функций",
#     "optimization": "Оптимизация скорости"
# }

# # НОВЫЙ СЛОВАРЬ: Подуслуги для консультаций
# CONSULT_SUB_SERVICES = {
#     "logic_design": "Поможем спроектировать логику бота от А до Я под вашу задачу",
#     "estimation": "Оценим сложность, сроки, подскажем лучшие практики"
# }

# # НОВЫЙ ОБЪЕДИНЕННЫЙ СЛОВАРЬ
# ALL_SUB_SERVICES = {**DEV_SUB_SERVICES, **
#                     SUPPORT_SUB_SERVICES, **CONSULT_SUB_SERVICES}


# def get_services_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"service_{key}"))
#     builder.row(InlineKeyboardButton(text="✍️ Оставить заявку",
#                 callback_data="start_application"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад в меню", callback_data="back_to_main"))
#     return builder.as_markup()

# # Функция для подуслуг разработки


# def get_dev_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in DEV_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # НОВАЯ ФУНКЦИЯ для подуслуг сопровождения


# def get_support_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SUPPORT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # НОВАЯ ФУНКЦИЯ для подуслуг консультаций


# def get_consult_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in CONSULT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()


# def get_choose_service_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"form_service_{key}"))
#     return builder.as_markup()

# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import InlineKeyboardButton

# # Основные услуги
# SERVICE_NAMES = {
#     "dev": "Разработка Telegram-ботов под ключ",
#     "mini_app": "Создание Mini Apps",
#     "support": "Сопровождение и доработка ботов",
#     "consult": "Консультации и проектирование"
# }

# # Подуслуги для разработки
# DEV_SUB_SERVICES = {
#     "automation": "Автоматизация заявок, рассылок, FAQ, квизов",
#     "funnels": "Воронки, формы, CRM-интеграции"
# }

# # НОВЫЙ СЛОВАРЬ: Подуслуги для Mini Apps
# MINI_APP_SUB_SERVICES = {
#     "interface": "Интерфейс с кнопками, формами, каталогами",
#     "integration": "Подключение к API, базам данных, платёжным системам"
# }

# # Подуслуги для сопровождения
# SUPPORT_SUB_SERVICES = {
#     "support_existing": "Поддержка существующих решений",
#     "refactoring": "Рефакторинг, добавление новых функций",
#     "optimization": "Оптимизация скорости"
# }

# # Подуслуги для консультаций
# CONSULT_SUB_SERVICES = {
#     "logic_design": "Поможем спроектировать логику бота от А до Я под вашу задачу",
#     "estimation": "Оценим сложность, сроки, подскажем лучшие практики"
# }

# # ОБНОВЛЕННЫЙ ОБЪЕДИНЕННЫЙ СЛОВАРЬ
# ALL_SUB_SERVICES = {
#     **DEV_SUB_SERVICES,
#     **MINI_APP_SUB_SERVICES,
#     **SUPPORT_SUB_SERVICES,
#     **CONSULT_SUB_SERVICES
# }


# def get_services_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"service_{key}"))
#     builder.row(InlineKeyboardButton(text="✍️ Оставить заявку",
#                 callback_data="start_application"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад в меню", callback_data="back_to_main"))
#     return builder.as_markup()

# # Функция для подуслуг разработки


# def get_dev_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in DEV_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # НОВАЯ ФУНКЦИЯ для подуслуг Mini Apps


# def get_mini_app_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in MINI_APP_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # Функция для подуслуг сопровождения


# def get_support_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SUPPORT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # Функция для подуслуг консультаций


# def get_consult_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in CONSULT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()


# def get_choose_service_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"form_service_{key}"))
#     return builder.as_markup()

# from aiogram.utils.keyboard import InlineKeyboardBuilder
# from aiogram.types import InlineKeyboardButton

# # --- DATA DICTIONARIES ---

# SERVICE_NAMES = {
#     "dev": "Разработка Telegram-ботов под ключ",
#     "mini_app": "Создание Mini Apps",
#     "support": "Сопровождение и доработка ботов",
#     "consult": "Консультации и проектирование"
# }

# DEV_SUB_SERVICES = {
#     "automation": "Автоматизация заявок, рассылок, FAQ, квизов",
#     "funnels": "Воронки, формы, CRM-интеграции"
# }

# MINI_APP_SUB_SERVICES = {
#     "interface": "Интерфейс с кнопками, формами, каталогами",
#     "integration": "Подключение к API, базам данных, платёжным системам"
# }

# SUPPORT_SUB_SERVICES = {
#     "support_existing": "Поддержка существующих решений",
#     "refactoring": "Рефакторинг, добавление новых функций",
#     "optimization": "Оптимизация скорости"
# }

# CONSULT_SUB_SERVICES = {
#     "logic_design": "Поможем спроектировать логику бота от А до Я под вашу задачу",
#     "estimation": "Оценим сложность, сроки, подскажем лучшие практики"
# }

# ALL_SUB_SERVICES = {
#     **DEV_SUB_SERVICES,
#     **MINI_APP_SUB_SERVICES,
#     **SUPPORT_SUB_SERVICES,
#     **CONSULT_SUB_SERVICES
# }

# # СЛОВАРЬ: Описания для каждой подуслуги
# SERVICE_DESCRIPTIONS = {
#     "automation": "Создадим бота, который будет автоматически отвечать на частые вопросы (FAQ), проводить опросы (квизы), регистрировать заявки и делать информационные рассылки вашим подписчикам.",
#     "funnels": "Разработаем сложную логику воронок продаж, интегрируем формы для сбора данных и подключим бота к вашей CRM-системе (amoCRM, Bitrix24 и др.) для автоматической передачи лидов.",
#     "interface": "Спроектируем и разработаем удобный пользовательский интерфейс для вашего Mini App, включая навигацию, каталоги товаров или услуг, интерактивные формы и кнопки.",
#     "integration": "Обеспечим надежную интеграцию вашего Mini App с внешними сервисами, базами данных, API и платежными системами, чтобы приложение работало быстро и стабильно.",
#     "support_existing": "Возьмем на себя техническую поддержку вашего бота, обеспечим его бесперебойную работу 24/7, будем следить за обновлениями и оперативно устранять ошибки.",
#     "refactoring": "Проведем аудит и рефакторинг кода вашего существующего бота, чтобы улучшить его структуру, читаемость и упростить добавление новых функций в будущем.",
#     "optimization": "Проанализируем производительность вашего бота и проведем оптимизацию для увеличения скорости ответа и способности выдерживать высокие нагрузки.",
#     "logic_design": "Проведем с вами серию встреч, чтобы детально разобрать вашу бизнес-задачу и спроектировать оптимальную архитектуру и логику будущего бота.",
#     "estimation": "Поможем оценить реалистичные сроки и стоимость разработки вашего проекта, а также поделимся лучшими практиками и технологическими решениями на рынке.",
# }

# # СЛОВАРЬ: Для навигации "Назад"
# SUB_SERVICE_TO_MAIN_MAP = {
#     **{key: "dev" for key in DEV_SUB_SERVICES},
#     **{key: "mini_app" for key in MINI_APP_SUB_SERVICES},
#     **{key: "support" for key in SUPPORT_SUB_SERVICES},
#     **{key: "consult" for key in CONSULT_SUB_SERVICES},
# }


# # --- KEYBOARD GENERATORS ---

# def get_services_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SERVICE_NAMES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"service_{key}"))
#     builder.row(InlineKeyboardButton(text="✍️ Оставить заявку",
#                 callback_data="start_application"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад в меню", callback_data="back_to_main"))
#     return builder.as_markup()

# # Функции для подменю


# def get_dev_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in DEV_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()


# def get_mini_app_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in MINI_APP_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()


# def get_support_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in SUPPORT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()


# def get_consult_options_keyboard():
#     builder = InlineKeyboardBuilder()
#     for key, value in CONSULT_SUB_SERVICES.items():
#         builder.row(InlineKeyboardButton(
#             text=value, callback_data=f"sub_service_{key}"))
#     builder.row(InlineKeyboardButton(
#         text="⬅️ Назад к услугам", callback_data="back_to_services"))
#     return builder.as_markup()

# # НОВАЯ ФУНКЦИЯ: Клавиатура для вида с описанием


# def get_description_keyboard(sub_service_key: str):
#     main_service_key = SUB_SERVICE_TO_MAIN_MAP.get(sub_service_key)
#     builder = InlineKeyboardBuilder()
#     builder.row(InlineKeyboardButton(
#         text="✍️ Оставить заявку по этой услуге", callback_data=f"apply_{sub_service_key}"))
#     builder.row(InlineKeyboardButton(text="⬅️ Назад к подуслугам",
#                 callback_data=f"service_{main_service_key}"))
#     return builder.as_markup()
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton

# --- DATA DICTIONARIES ---

SERVICE_NAMES = {
    "dev": "Разработка Telegram-ботов под ключ",
    "mini_app": "Создание Mini Apps",
    "support": "Сопровождение и доработка ботов",
    "consult": "Консультации и проектирование"
}

DEV_SUB_SERVICES = {
    "automation": "Автоматизация заявок, рассылок, FAQ, квизов",
    "funnels": "Воронки, формы, CRM-интеграции"
}

MINI_APP_SUB_SERVICES = {
    "interface": "Интерфейс с кнопками, формами, каталогами",
    "integration": "Подключение к API, базам данных, платёжным системам"
}

SUPPORT_SUB_SERVICES = {
    "support_existing": "Поддержка существующих решений",
    "refactoring": "Рефакторинг, добавление новых функций",
    "optimization": "Оптимизация скорости"
}

CONSULT_SUB_SERVICES = {
    "logic_design": "Поможем спроектировать логику бота от А до Я под вашу задачу",
    "estimation": "Оценим сложность, сроки, подскажем лучшие практики"
}

ALL_SUB_SERVICES = {
    **DEV_SUB_SERVICES,
    **MINI_APP_SUB_SERVICES,
    **SUPPORT_SUB_SERVICES,
    **CONSULT_SUB_SERVICES
}

SERVICE_DESCRIPTIONS = {
    "automation": "Создадим бота, который будет автоматически отвечать на частые вопросы (FAQ), проводить опросы (квизы), регистрировать заявки и делать информационные рассылки вашим подписчикам.",
    "funnels": "Разработаем сложную логику воронок продаж, интегрируем формы для сбора данных и подключим бота к вашей CRM-системе (amoCRM, Bitrix24 и др.) для автоматической передачи лидов.",
    "interface": "Спроектируем и разработаем удобный пользовательский интерфейс для вашего Mini App, включая навигацию, каталоги товаров или услуг, интерактивные формы и кнопки.",
    "integration": "Обеспечим надежную интеграцию вашего Mini App с внешними сервисами, базами данных, API и платежными системами, чтобы приложение работало быстро и стабильно.",
    "support_existing": "Возьмем на себя техническую поддержку вашего бота, обеспечим его бесперебойную работу 24/7, будем следить за обновлениями и оперативно устранять ошибки.",
    "refactoring": "Проведем аудит и рефакторинг кода вашего существующего бота, чтобы улучшить его структуру, читаемость и упростить добавление новых функций в будущем.",
    "optimization": "Проанализируем производительность вашего бота и проведем оптимизацию для увеличения скорости ответа и способности выдерживать высокие нагрузки.",
    "logic_design": "Проведем с вами серию встреч, чтобы детально разобрать вашу бизнес-задачу и спроектировать оптимальную архитектуру и логику будущего бота.",
    "estimation": "Поможем оценить реалистичные сроки и стоимость разработки вашего проекта, а также поделимся лучшими практиками и технологическими решениями на рынке.",
}

SUB_SERVICE_TO_MAIN_MAP = {
    **{key: "dev" for key in DEV_SUB_SERVICES},
    **{key: "mini_app" for key in MINI_APP_SUB_SERVICES},
    **{key: "support" for key in SUPPORT_SUB_SERVICES},
    **{key: "consult" for key in CONSULT_SUB_SERVICES},
}


# --- KEYBOARD GENERATORS ---

def get_services_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in SERVICE_NAMES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"service_{key}"))
    builder.row(InlineKeyboardButton(text="✍️ Оставить заявку",
                callback_data="start_application"))
    builder.row(InlineKeyboardButton(
        text="⬅️ Назад в меню", callback_data="back_to_main"))
    return builder.as_markup()


def get_dev_options_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in DEV_SUB_SERVICES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"sub_service_{key}"))
    builder.row(InlineKeyboardButton(
        text="⬅️ Назад к услугам", callback_data="back_to_services"))
    return builder.as_markup()


def get_mini_app_options_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in MINI_APP_SUB_SERVICES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"sub_service_{key}"))
    builder.row(InlineKeyboardButton(
        text="⬅️ Назад к услугам", callback_data="back_to_services"))
    return builder.as_markup()


def get_support_options_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in SUPPORT_SUB_SERVICES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"sub_service_{key}"))
    builder.row(InlineKeyboardButton(
        text="⬅️ Назад к услугам", callback_data="back_to_services"))
    return builder.as_markup()


def get_consult_options_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in CONSULT_SUB_SERVICES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"sub_service_{key}"))
    builder.row(InlineKeyboardButton(
        text="⬅️ Назад к услугам", callback_data="back_to_services"))
    return builder.as_markup()


def get_description_keyboard(sub_service_key: str):
    main_service_key = SUB_SERVICE_TO_MAIN_MAP.get(sub_service_key)
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text="✍️ Оставить заявку по этой услуге", callback_data=f"apply_{sub_service_key}"))
    builder.row(InlineKeyboardButton(text="⬅️ Назад к подуслугам",
                callback_data=f"back_to_main_service_{main_service_key}"))
    return builder.as_markup()

# Эта функция была пропущена в вашем коде


def get_choose_service_keyboard():
    builder = InlineKeyboardBuilder()
    for key, value in SERVICE_NAMES.items():
        builder.row(InlineKeyboardButton(
            text=value, callback_data=f"form_service_{key}"))
    return builder.as_markup()
