import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import aiofiles
import yaml

logger = logging.getLogger(__name__)


class TelegramBot:
    def __init__(self, config):
        self.config = config
        self.bot = Bot(token=config['bot']['token'])
        self.dp = Dispatcher()
        self.setup_handlers()

    def setup_handlers(self):
        """Настройка обработчиков команд"""

        @self.dp.message(Command("start"))
        async def start_handler(message: types.Message):
            if message.from_user.id != self.config['bot']['admin_id']:
                await message.answer("❌ Доступ запрещен")
                return

            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="📊 Статистика", callback_data="stats")],
                [InlineKeyboardButton(text="🔄 Парсить последние", callback_data="parse_last")],
                [InlineKeyboardButton(text="⚙️ Настройки", callback_data="settings")],
                [InlineKeyboardButton(text="👥 Парсить пользователей", callback_data="parse_users")]
            ])

            await message.answer(
                "🤖 Telegram Grabber Bot\n\n"
                "Выберите действие:",
                reply_markup=keyboard
            )

        @self.dp.callback_query(F.data == "stats")
        async def stats_handler(callback: types.CallbackQuery):
            stats = await self.get_stats()
            await callback.message.edit_text(
                f"📊 Статистика:\n{stats}",
                reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                    [InlineKeyboardButton(text="◀️ Назад", callback_data="back_main")]
                ])
            )

        @self.dp.callback_query(F.data == "parse_last")
        async def parse_last_handler(callback: types.CallbackQuery):
            await callback.message.edit_text(
                "🔄 Парсим последние посты...",
                reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                    [InlineKeyboardButton(text="◀️ Назад", callback_data="back_main")]
                ])
            )
            # Здесь будет вызов парсера

        @self.dp.callback_query(F.data == "parse_users")
        async def parse_users_handler(callback: types.CallbackQuery):
            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="👥 Из чата", callback_data="parse_chat_users")],
                [InlineKeyboardButton(text="💬 Из комментариев", callback_data="parse_comment_users")],
                [InlineKeyboardButton(text="◀️ Назад", callback_data="back_main")]
            ])
            await callback.message.edit_text("Выберите источник для парсинга пользователей:", reply_markup=keyboard)

    async def get_stats(self):
        """Получение статистики"""
        try:
            with open('logs/bot.log', 'r', encoding='utf-8') as f:
                lines = f.readlines()[-15:]
                return "".join(lines)
        except:
            return "Статистика недоступна"

    async def run(self):
        """Запуск бота"""
        logger.info("Запуск Telegram бота...")
        await self.dp.start_polling(self.bot)