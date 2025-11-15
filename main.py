import json
import asyncio
from core.faucet import run_faucet
from core.games import run_games

# Функция для загрузки конфигурации
def load_config():
    """Загружает настройки из config.json."""
    try:
        with open("config.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Ошибка: файл config.json не найден")
        return None
    except Exception as e:
        print(f"Ошибка при чтении config.json: {e}")
        return None

# Функция для загрузки прокси
def load_proxies():
    """Загружает прокси из proxy.txt."""
    try:
        with open("proxy.txt", "r") as file:
            proxies = [line.strip() for line in file if line.strip()]
        print(f"Найдено {len(proxies)} прокси")
        return proxies
    except FileNotFoundError:
        print("Предупреждение: файл proxy.txt не найден, работаем без прокси")
        return []
    except Exception as e:
        print(f"Ошибка при чтении proxy.txt: {e}")
        return []

# Функция для отображения меню
def show_menu():
    """Показывает консольное меню для выбора модуля."""
    print("\n=== Меню ===")
    print("1. Кран Irys")
    print("2. Игры")
    print("0. Выход")
    return input("Выберите модуль (0-2): ")

# Основная функция
async def main():
    config = load_config()
    if not config:
        return

    proxies = load_proxies()

    while True:
        choice = show_menu()
        
        if choice == "1":
            print("\nЗапускаем модуль крана Irys...")
            await run_faucet(config, proxies)
        elif choice == "2":
            print("\nЗапускаем модуль игр...")
            await run_games(config, proxies)
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор, попробуйте снова.")

# Запускаем скрипт
if __name__ == "__main__":
    asyncio.run(main())