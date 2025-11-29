import requests
import os
from typing import Optional
from lovelyplnassistant.messages import get_random_message


class TelegramNotifier:
    """
    Kelas helper untuk mengirim pesan ke Telegram Bot API.
    """

    def __init__(self, bot_token: str, chat_id: str) -> None:
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    def send(self, message: str) -> bool:
        """
        Mengirim pesan ke Telegram dan mengembalikan status keberhasilannya.

        Args:
            message (str): Pesan yang akan dikirim.

        Returns:
            bool: True jika sukses, False jika gagal.
        """
        payload = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": "HTML",
        }

        try:
            response = requests.post(self.base_url, data=payload, timeout=30)
            response.raise_for_status()
            return True
        except requests.RequestException as e:
            print(f"[ERROR] Gagal mengirim pesan: {e}")
            return False

def run() -> None:
    """
    Entry point utama untuk mengirim pesan reminder.
    BOT_TOKEN dan CHAT_ID wajib ada di environment variables.
    """
    bot_token = os.getenv("BOT_TOKEN")
    chat_id = os.getenv("CHAT_ID")

    if not bot_token or not chat_id:
        print("[ERROR] BOT_TOKEN atau CHAT_ID belum diset di environment.")
        return
    
    notifier = TelegramNotifier(bot_token, chat_id)
    message = get_random_message()

    if notifier.send(message):
        print("[INFO] Pesan berhasil dikirim.")
    else:
        print("[ERROR] Pesan gagal dikirim.")


if __name__ == "__main__":
    run()