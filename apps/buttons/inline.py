from aiogram import F
from aiogram.types import InlineKeyboardButton, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext

from apps.dispatcher import dp
from apps.states import MenuState


async def main_menu(call: CallbackQuery):
    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="🔎 Restoran Menyusi", callback_data="menu"),
        InlineKeyboardButton(text="📞 Bog'lanish", callback_data="contact"),
    )
    ikb.adjust(2)

    await call.message.edit_text(
        "🙂 Quyidagilardan birini tanlang:",
        reply_markup=ikb.as_markup()
    )


@dp.callback_query(F.data == "back_main")
async def back_main(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await main_menu(call)


@dp.callback_query(F.data == "menu")
async def menu(call: CallbackQuery, state: FSMContext):
    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="🥗 Salatlar", callback_data="salats"),
        InlineKeyboardButton(text="🍕 FastFood", callback_data="fastfood"),
        InlineKeyboardButton(text="🍜 Issiq taomlar", callback_data="hot"),
        InlineKeyboardButton(text="⬅ Orqaga", callback_data="back_main"),
    )
    ikb.adjust(1)

    await call.message.edit_text(
        "🍽 Kategoriyani tanlang:",
        reply_markup=ikb.as_markup()
    )


@dp.callback_query(F.data == "salats")
async def salats(call: CallbackQuery, state: FSMContext):
    await state.set_state(MenuState.salats)

    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="Sezar", callback_data="food_sezar"),
        InlineKeyboardButton(text="Olivye", callback_data="food_olivye"),
        InlineKeyboardButton(text="⬅ Orqaga", callback_data="menu"),
    )
    ikb.adjust(1)

    await call.message.edit_text(
        "🥗 Salatlar:",
        reply_markup=ikb.as_markup()
    )


#
@dp.callback_query(F.data == "fastfood")
async def fastfood(call: CallbackQuery, state: FSMContext):
    await state.set_state(MenuState.fastFood)

    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="Burger", callback_data="food_burger"),
        InlineKeyboardButton(text="Hot-dog", callback_data="food_hotdog"),
        InlineKeyboardButton(text="⬅ Orqaga", callback_data="menu"),
    )
    ikb.adjust(1)

    await call.message.edit_text(
        "🍕 FastFood:",
        reply_markup=ikb.as_markup()
    )


@dp.callback_query(F.data == "hot")
async def hot(call: CallbackQuery, state: FSMContext):
    await state.set_state(MenuState.hot_dishes)

    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="Osh", callback_data="food_osh"),
        InlineKeyboardButton(text="Sho'rva", callback_data="food_shorva"),
        InlineKeyboardButton(text="⬅ Orqaga", callback_data="menu"),
    )
    ikb.adjust(1)

    await call.message.edit_text(
        "🍜 Issiq taomlar:",
        reply_markup=ikb.as_markup()
    )


@dp.callback_query(F.data.startswith("food_"))
async def food_info(call: CallbackQuery):
    data = call.data.split("_")[1]

    foods = {
        "sezar": "🥗 Sezar salati\n\nTarkibi: tovuq go'shti, salat bargi, sous, sir",
        "olivye": "🥗 Olivye\n\nTarkibi: kartoshka, tuxum, kolbasa, mayonez",
        "burger": "🍔 Burger\n\nTarkibi: go'sht, non, pomidor, sous",
        "hotdog": "🌭 Hot-dog\n\nTarkibi: sosiska, non, ketchup",
        "osh": "🍚 Osh\n\nTarkibi: guruch, go'sht, sabzi, yog'",
        "shorva": "🍜 Sho'rva\n\nTarkibi: go'sht, kartoshka, sabzavot",
    }

    text = foods.get(data, "Topilmadi")

    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="⬅ Orqaga", callback_data="menu")
    )

    await call.message.edit_text(
        text,
        reply_markup=ikb.as_markup()
    )
