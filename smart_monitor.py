import asyncio
import yaml
import re
from pyrogram import Client, filters, idle
from pyrogram.types import Message


async def main():
    with open('config.yaml', 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    filters_config = config.get('filters', {})

    app = Client(
        "moldova_session",
        api_id=21185009,
        api_hash="8b28c49870c154b4d3b1be4d81c235bb",
        phone_number="+37369088341"
    )

    @app.on_message(filters.chat(-1001932857825))
    async def smart_handler(client: Client, message: Message):
        if message.text:
            text = message.text

            # ПРОВЕРКА ЧЕРНОГО СПИСКА
            for bad_word in filters_config.get('blacklist', []):
                if bad_word.lower() in text.lower():
                    print(f"🚫 Пропущено: {bad_word}")
                    return

            # ЗАМЕНА USERNAME И ССЫЛОК
            if filters_config.get('replace_usernames', True):
                text = re.sub(r'@\w+', '[USER]', text)
            if filters_config.get('replace_links', True):
                text = re.sub(r'http\S+', '[LINK]', text)

            print(f"✅ ОТПРАВЛЯЕМ: {text[:80]}...")
            await client.send_message("@Testgrabb12", text)
            print("📤 Отправлено в канал!")

    # ЗАПУСК КЛИЕНТА
    await app.start()
    print("🔄 УМНЫЙ МОНИТОРИНГ ЗАПУЩЕН")
    print("📥 Ожидаем КАЧЕСТВЕННЫЕ сообщения...")
    print("⏹️ Ctrl+C для остановки")

    # БЕСКОНЕЧНОЕ ОЖИДАНИЕ
    await idle()

    # ОСТАНОВКА
    await app.stop()


if __name__ == "__main__":
    asyncio.run(main())