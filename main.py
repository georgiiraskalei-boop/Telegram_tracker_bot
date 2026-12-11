from pathlib import Path
import time

from storage import ExpenseStorage
from telegram_client import TelegramClient, load_token
from work_logic import handle_message


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    token = load_token(base_dir / "my_first_bot_token.json")
    storage = ExpenseStorage(base_dir / "expenses.db")
    client = TelegramClient(token=token, timeout=20)

    offset = 0
    while True:
        response = client.get_updates(offset=offset, timeout=10)
        if not response.get("ok"):
            time.sleep(3)
            continue

        for update in response.get("result", []):
            update_id = update.get("update_id")
            if isinstance(update_id, int):
                offset = update_id + 1

            message = update.get("message")
            if not isinstance(message, dict):
                continue

            chat = message.get("chat") or {}
            chat_id = chat.get("id")
            text = message.get("text")

            if not isinstance(chat_id, int) or not isinstance(text, str):
                continue

            reply_text, markup = handle_message(chat_id=chat_id, text=text, storage=storage)
            client.send_message(chat_id=chat_id, text=reply_text, reply_markup=markup)

        time.sleep(0.5)


if __name__ == "__main__":
    main()