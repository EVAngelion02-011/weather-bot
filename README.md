# Weather Bot

Discord‑бот, который получает текущую погоду и отправляет её в канал через Webhook.

## Функции
- Получение погоды по API
- Отправка сообщения в Discord через Webhook
- Логирование ошибок
- Настройки через `.env`

## Установка
1. Клонируй репозиторий или скачай файлы.
2. Установи зависимости:
   pip install -r requirements.txt

## Настройка
Создай файл `.env`:

DISCORD_WEBHOOK="https://discord.com/api/webhooks/..."

## Запуск
```
python main.py
```
