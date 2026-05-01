import requests
from flask import current_app

def send_telegram(message):
    token = current_app.config.get("TELEGRAM_TOKEN")
    chat_id = current_app.config.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("❌ TELEGRAM CONFIG KOSONG")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    try:
        res = requests.post(url, data={
            "chat_id": chat_id,
            "text": message
        })
        print("TELEGRAM RESPONSE:", res.text)
    except Exception as e:
        print("Telegram error:", e)