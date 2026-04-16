from aiogram import  Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from apps.env_data import ENV


TOKEN = ENV.bot.BOT_TOKEN
dp = Dispatcher(storage=MemoryStorage())