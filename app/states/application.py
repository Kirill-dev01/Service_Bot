from aiogram.fsm.state import State, StatesGroup


class ApplicationStates(StatesGroup):
    choosing_service = State()
    getting_name = State()
    getting_phone = State()
