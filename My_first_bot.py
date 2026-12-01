import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

token_path = Path(__file__).resolve().parent / "my_first_bot_token.json"

with open(token_path, "r", encoding="utf-8-sig") as file:
    config = json.load(file)

token = config["bot_token"]
offset = 0

while True:
    get_updates_url = f"https://api.telegram.org/bot{token}/getUpdates?offset={offset}"

    with urllib.request.urlopen(get_updates_url) as response:
        updates_data = json.loads(response.read().decode("utf-8"))

    for update in updates_data["result"]:
        offset = update["update_id"] + 1
        message = update.get("message", {})
        chat_id = message.get("chat", {}).get("id")
        user_text = message.get("text")

        if chat_id and user_text:
            reply_text = f"Ты написал: {user_text}"
            encoded_text = urllib.parse.quote(reply_text)
            send_url = (
                f"https://api.telegram.org/bot{token}/sendMessage"
                f"?chat_id={chat_id}&text={encoded_text}"
            )
            with urllib.request.urlopen(send_url):
                pass

    time.sleep(2)