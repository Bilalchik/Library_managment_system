import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    "send-daily-new-books-digest": {
        "task": "apps.notifications.tasks.send_new_books_digest",
        "schedule": crontab(hour=9, minute=0),
    },
    "send-daily-anniversary-notifications": {
        "task": "apps.notifications.tasks.send_anniversary_books_notifications",
        "schedule": crontab(hour=10, minute=0),
    },
}
