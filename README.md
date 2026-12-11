# Telegram Expense Tracker Bot

Навчальний проєкт Telegram-бота для обліку витрат на чистому Python (стандартна бібліотека без зовнішніх залежностей) з розділенням на транспортний шар, бізнес-логіку, сховище SQLite та цикл опитування (Long Polling).

## Архітектура проєкту

Проєкт розбитий на чотири модулі з чіткими зонами відповідальності:

* `main.py` — точка входу та цикл Long Polling (`getUpdates`), оновлює `offset`, фільтрує вхідні текстові повідомлення за `chat_id` і передає їх у бізнес-логіку.
* `telegram_client.py` — завантаження токена з JSON-файлу (`load_token`) та HTTP-клієнт `TelegramClient` на базі `urllib.request` для викликів `getUpdates` і `sendMessage`.
* `work_logic.py` — розбір текстового формату витрат (`parse_expense`), валідація суми й дати (`ДД.ММ.РРРР`), клавіатура в Telegram (`MAIN_KEYBOARD`) та обробка команд/кнопок (`handle_message`).
* `storage.py` — робота з локальною базою даних SQLite (`ExpenseStorage`): створення таблиці `expenses`, додавання записів (`add_expense`) та вибірка останніх записів користувача (`get_recent`).

## Структура файлів

```text
.
├── main.py
├── telegram_client.py
├── work_logic.py
├── storage.py
├── .gitignore
└── README.md
