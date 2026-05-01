import os

class Config:
    SECRET_KEY = "secret"
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    TELEGRAM_TOKEN = "8778347547:AAF5yTYHnxkLmkG9QLq9PG-vMjVkJPCrGCE"
    TELEGRAM_CHAT_ID = "1377322933"

    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")