import requests
from dotenv import load_dotenv
import os
load_dotenv()

telegram_api = os.getenv("TELEGRAM_API")
telegram_base = f"https://api.telegram.org/bot{telegram_api}/"

class SendToTelegram:
    def __init__(self, chat_id):
        self.chat_id = chat_id

    def send_message(self, message):
        url = telegram_base + "sendMessage"
        payload = {
            "chat_id": self.chat_id,
            "text": message
        }
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Failed to send message: {e}")
