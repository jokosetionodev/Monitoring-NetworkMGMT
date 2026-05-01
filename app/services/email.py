import smtplib
from email.mime.text import MIMEText
from flask import current_app

def send_email(message):
    sender = current_app.config["EMAIL_USER"]
    password = current_app.config["EMAIL_PASS"]
    receiver = sender

    msg = MIMEText(message)
    msg["Subject"] = "Server Alert"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)