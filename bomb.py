import asyncio
import sys
from telethon import TelegramClient

# Официальные публичные ключи Telegram Desktop
API_ID = 2040  
API_HASH = 'b18441a1ff607e10a989891a5462e627'  

# Настройки отправки 
TARGET = '@username'  
MESSAGE = "любой"
COUNT = 2000
DELAY = 1.5

async def main():
    print("Инициализация клиента Telegram...")
    try:
        client = TelegramClient('my_session', API_ID, API_HASH)
        await client.start()
        
        print(f"\nУспешное подключение! Начинаю отправку для {TARGET}...")
        
        for i in range(1, COUNT + 1):
            await client.send_message(TARGET, MESSAGE)
            print(f"[{i}/{COUNT}] Отправлено: '{MESSAGE}'")
            await asyncio.sleep(DELAY)
            
        print("\nГотово! Все сообщения отправлены.")
        await client.disconnect()
        
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")

if __name__ == '__main__':
    # Эта строчка гарантирует запуск в любой версии Python
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nСкрипт остановлен пользователем.")