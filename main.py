import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart
from apps.buttons.inline import *
from apps.dispatcher import dp


BOT_TOKEN ="8676452463:AAFzowxpRsa4hTfscVta9xdJas-uO8WifkU"



bot = Bot(token=BOT_TOKEN)



@dp.message(CommandStart())
async def start_handler(message: Message):
    ikb = InlineKeyboardBuilder()
    ikb.add(
        InlineKeyboardButton(text="🔎 Restoran Menyusi", callback_data="menu"),
        InlineKeyboardButton(text="📞 Bog'lanish", callback_data="contact"),
    )
    ikb.adjust(2)

    await message.answer(
        "🙂 Xush kelibsiz!\nQuyidagilardan birini tanlang:",
        reply_markup=ikb.as_markup()
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())