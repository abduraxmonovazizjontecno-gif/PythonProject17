from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from telegram import InlineKeyboardButton

from apps.dispatcher import dp


@dp.message(F.text == "/start")
async def start_bot(message: Message, state: FSMContext):
    await state.clear()
    ikb= InlineKeyboardBuilder()
    ikb.add(InlineKeyboardButton(text="🔎 Restoran Menyusi ",callback_data="restoran"),
        InlineKeyboardButton(text="📞 Biz bilan Bog'lanish",callback_data="bilan"),
    )
    ikb.adjust(2)
    await message.answer(
        "🙂 Quyidagilardan birini tanlang:",
        reply_markup=ikb.as_markup())