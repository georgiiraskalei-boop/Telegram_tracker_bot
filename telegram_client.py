import json
from pathlib import Path
import urllib.request


def load_token(token_path: Path) -> str:
    with open(token_path, "r", encoding="utf-8-sig") as file:
        config = json.load(file)
    return config["bot_token"]


class TelegramClient:
    def __init__(self, token: str, timeout: int = 15) -> None:
        self.token = token
        self.timeout = timeout
        self.base_url = f"https://api.telegram.org/bot{self.token}"

    def _request(self, method: str, payload: dict | None = None) -> dict:
        url = f"{self.base_url}/{method}"
        body = json.dumps(payload or {}).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                raw_body = response.read().decode("utf-8")
            return json.loads(raw_body)
        except Exception as exc:
            return {"ok": False, "error": str(exc)}

    def get_updates(self, offset: int = 0, timeout: int = 10) -> dict:
        return self._request("getUpdates", {"offset": offset, "timeout": timeout})

    def send_message(
        self,
        chat_id: int,
        text: str,
        reply_markup: dict | None = None,
    ) -> dict:
        payload: dict = {"chat_id": chat_id, "text": text}
        if reply_markup is not None:
            payload["reply_markup"] = reply_markup
        return self._request("sendMessage", payload)