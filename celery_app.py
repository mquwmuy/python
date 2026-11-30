
import os
import time

from celery import Celery

CELERY_BROKER = os.getenv(
    "CELERY_BROKER",
    "redis://localhost:6379/0"
)

celery_app = Celery(
    "tasks",
    broker=CELERY_BROKER,
    backend=CELERY_BROKER
)


@celery_app.task(name="send_welcome_email")
def send_welcome_email(email: str):
    print(f"Началась отправка письма на {email}")

    time.sleep(10)

    print(f"Письмо успешно отправлено на {email}")

    return {
        "message": "Письмо успешно отправлено",
        "email": email
    }
