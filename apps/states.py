from aiogram.fsm.state import StatesGroup, State


class MenuState(StatesGroup):
    salats= State()
    fastFood= State()
    hot_dishes= State()



