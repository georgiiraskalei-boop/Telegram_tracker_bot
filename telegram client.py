import json
from pathlib import Path
import urllib.parse
import urllib.request
def load_token(token_path:Path)->str:
    with open (token_path,"r",encoding="utf-8-sig") as file:
        config=json.load(file)
    return config ["bot_token"]    
class TelegramClient:
    def __init__(self,token: str,timeout: int=15) -> None:
        self.token=token
        self.timeout=timeout
        self.base_url=f"https://api.telegram.org/bot{self.token}"
    def _request(self,url:str)->dict:
        try:
            with urllib.request.urlopen(url, timeout=self.timeout) as response:
                raw_body = response.read().decode("utf-8")
            return json.loads(raw_body)
        except Exception as exc:
            return {"ok": False, "error": str(exc)}

    def get_updates(self, offset: int = 0) -> dict:
        url = f"{self.base_url}/getUpdates?offset={offset}"
        return self._request(url)

    def send_message(self, chat_id: int, text: str) -> dict:
        encoded_text = urllib.parse.quote(text)
        url = f"{self.base_url}/sendMessage?chat_id={chat_id}&text={encoded_text}"
        return self._request(url)


