import logging
import os
from aiogram import Bot, Dispatcher, executor, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from bot_token import BOT_TOKEN

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)

dp = Dispatcher(bot, storage=MemoryStorage())


class WarpointState(StatesGroup):
    waiting_for_text = State()


@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    await message.answer("Введите кодовое слово:")
    await WarpointState.waiting_for_text.set()


@dp.message_handler(state=WarpointState.waiting_for_text)
async def check_input(message: types.Message, state: FSMContext):
    if message.text.lower() == "warpoint":
        await message.answer(
            "Молодец!\n"
            "Отправляйся на улицу Днепровская 27 ст.2 2 эт к 19:00"
        )
        await state.finish()
    else:
        await message.answer("Ошибка! Попробуй еще")
        # stays in same state automatically


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
