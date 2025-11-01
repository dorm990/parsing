import asyncio
from pyrogram import Client


async def main():
    app = Client(
        "canada_session",
        api_id=24357353,
        api_hash="97b41de56606f341539e33bcd87863ac",
        phone_number="+15485800449"
    )

    async with app:
        print("🔍 Ищем все каналы и чаты...")

        found_gocio = False

        async for dialog in app.get_dialogs():
            chat = dialog.chat

            # Проверяем что у чата есть название
            if hasattr(chat, 'title') and chat.title:
                title_lower = chat.title.lower()

                # Ищем наш канал
                if "gocio" in title_lower or "kazik" in title_lower:
                    print(f"🎯 НАЙДЕН КАНАЛ: {chat.title}")
                    print(f"📋 ID: {chat.id}")
                    print(f"📝 Тип: {chat.type}")
                    print("---")
                    found_gocio = True

                # Показываем все каналы (первые 10)
                if chat.type in ["channel", "supergroup"]:
                    print(f"📁 {chat.title} -> ID: {chat.id}")

            # Чаты без названия (личные)
            elif hasattr(chat, 'first_name') and chat.first_name:
                print(f"👤 {chat.first_name} {chat.last_name or ''} -> ID: {chat.id}")

        if not found_gocio:
            print("❌ Канал 'N$GOCIO KAZIK 🎰' не найден в диалогах")
            print("\n💡 Решение:")
            print("1. Убедись что подписан на канал")
            print("2. Открой канал в Telegram и напиши любое сообщение")
            print("3. Перезапусти скрипт")


if __name__ == "__main__":
    asyncio.run(main())