import asyncio
import yaml
from pyrogram import Client


async def main():
    print("=== PYROGRAM GRABBER (NEW ACCOUNT) ===")

    with open('config.yaml', 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    account = config['accounts'][0]
    mapping = config['mapping'][0]

    print(f"📱 Новый аккаунт: {account['phone']}")
    print(f"📥 Источник: {mapping['source']}")
    print(f"📤 Цель: {mapping['targets'][0]}")

    app = Client(
        "moldova_session",  # ⬅️ Новое имя сессии
        api_id=account['api_id'],
        api_hash=account['api_hash'],
        phone_number=account['phone']
    )

    async with app:
        print("✅ Клиент запущен! Парсим сообщения...")

        count = 0
        async for message in app.get_chat_history(mapping['source'], limit=5):
            if message.text:
                print(f"📥 Найдено: {message.text[:50]}...")
                await app.send_message(mapping['targets'][0], message.text)
                count += 1
                print(f"📤 Отправлено {count}/5")
                await asyncio.sleep(3)

        print(f"🎯 Готово! Переслано {count} сообщений в @Testgrabb12")


if __name__ == "__main__":
    asyncio.run(main())