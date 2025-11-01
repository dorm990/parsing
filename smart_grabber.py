import asyncio
import yaml
import re
from pyrogram import Client


async def main():
    print("=== УМНЫЙ ГРАББЕР С ФИЛЬТРАМИ ===")

    with open('config.yaml', 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    account = config['accounts'][0]
    mapping = config['mapping'][0]
    filters = config.get('filters', {})

    app = Client(
        "moldova_session",
        api_id=account['api_id'],
        api_hash=account['api_hash'],
        phone_number=account['phone']
    )

    async with app:
        print("✅ Клиент запущен!")

        count = 0
        async for message in app.get_chat_history(mapping['source'], limit=10):
            if message.text:
                text = message.text

                # ПРОВЕРКА ЧЕРНОГО СПИСКА
                skip_message = False
                for bad_word in filters.get('blacklist', []):
                    if bad_word.lower() in text.lower():
                        print(f"🚫 Пропущено (фильтр): {bad_word}")
                        skip_message = True
                        break

                if skip_message:
                    continue

                # ЗАМЕНА USERNAME
                if filters.get('replace_usernames', True):
                    text = re.sub(r'@\w+', '[USER]', text)

                # ЗАМЕНА ССЫЛОК
                if filters.get('replace_links', True):
                    text = re.sub(r'http\S+', '[LINK]', text)

                print(f"📥 ОК: {text[:80]}...")
                await app.send_message(mapping['targets'][0], text)
                count += 1
                print(f"📤 Отправлено {count}")
                await asyncio.sleep(3)

        print(f"🎯 Готово! Отфильтровано и отправлено {count} сообщений")


if __name__ == "__main__":
    asyncio.run(main())