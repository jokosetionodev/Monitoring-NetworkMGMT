from app.services.telegram import send_telegram
from app.services.email import send_email

def notify(message):
    try:
        send_telegram(message)
    except Exception as e:
        print("Telegram error:", e)

    try:
        send_email(message)
    except Exception as e:
        print("Email error:", e)