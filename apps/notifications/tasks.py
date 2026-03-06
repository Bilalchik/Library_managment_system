from datetime import timedelta

from celery import shared_task
from django.contrib.auth import get_user_model
from django.utils import timezone

from apps.books.models import Book
from apps.notifications.services import send_user_notification
from apps.references.constants.codes import NotificationKindCodes

User = get_user_model()


@shared_task
def send_new_books_digest() -> int:
    cutoff = timezone.now() - timedelta(hours=24)
    books = Book.objects.filter(created_at__gte=cutoff).prefetch_related("authors")

    if not books.exists():
        return 0

    users = User.objects.filter(is_active=True).exclude(email="")
    sent_count = 0

    for user in users:
        lines = [f"- {book.title} ({book.publication_date})" for book in books]
        message = "Books added in the last 24 hours:\n" + "\n".join(lines)
        send_user_notification(
            user=user,
            kind_code=NotificationKindCodes.NEW_BOOKS,
            subject="Daily books digest",
            message=message,
            payload={"book_ids": [book.id for book in books], "since": cutoff.isoformat()},
        )
        sent_count += 1

    return sent_count


@shared_task
def send_anniversary_books_notifications() -> int:
    today = timezone.localdate()
    years_to_notify = {5, 10, 20}

    books = Book.objects.filter(
        publication_date__month=today.month,
        publication_date__day=today.day,
    ).prefetch_related("authors")

    anniversary_books = []
    for book in books:
        years_passed = today.year - book.publication_date.year
        if years_passed in years_to_notify:
            anniversary_books.append((book, years_passed))

    if not anniversary_books:
        return 0

    users = User.objects.filter(is_active=True).exclude(email="")
    sent_count = 0

    for user in users:
        lines = [f"- {book.title}: {years} years" for book, years in anniversary_books]
        message = "Anniversary books for today:\n" + "\n".join(lines)
        send_user_notification(
            user=user,
            kind_code=NotificationKindCodes.ANNIVERSARY,
            subject="Anniversary books notification",
            message=message,
            payload={"book_ids": [book.id for book, _ in anniversary_books], "date": today.isoformat()},
        )
        sent_count += 1

    return sent_count
