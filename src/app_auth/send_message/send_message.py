import smtplib
import redis

from celery import Celery
from email.mime.text import MIMEText

from src.config import config


celery = Celery("worker", backend="redis://localhost:6379/0", broker="redis://localhost:6379/1")

@celery.task(name="send_task")
def send_message(email, user_name):
    
    with open("src/app_auth/send_message/message.html", "r", encoding="utf-8") as file:
        message = file.read()

    msg = MIMEText(message, "html")
    subject = "Добро пожаловать на Viewra — ваше пространство для видео!"
    msg["subject"] = subject
    msg["from"] = config.env_data.SMTP_USER
    msg["to"] = email

    try:
        server = smtplib.SMTP(host=config.env_data.SMTP_HOST, port=config.env_data.SMTP_PORT)
        server.starttls()
        server.login(config.env_data.SMTP_USER, config.env_data.SMTP_PASSWORD)
        server.sendmail(config.env_data.SMTP_USER, email, msg.as_string())
        server.close()
    except Exception as error:
        return error
    
    return True