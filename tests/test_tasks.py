import datetime

import pytest
from django.utils import timezone

from apps.books.models import Book
from apps.notifications.models import NotificationLog
from apps.notifications.tasks import send_anniversary_books_notifications, send_new_books_digest
from apps.references.constants.codes import NotificationKindCodes
from apps.references.models import NotificationKind
from tests.factories import BookFactory, UserFactory, get_notification_kind


@pytest.mark.django_db
def test_send_new_books_digest(monkeypatch):
    user = UserFactory(email="notify@example.com")
    recent_book = BookFactory()
    old_book = BookFactory()

    cutoff_time = timezone.now() - datetime.timedelta(days=2)
    Book.objects.filter(id=old_book.id).update(created_at=cutoff_time)

    sent = []

    def fake_send_user_notification(**kwargs):
        sent.append(kwargs)

    monkeypatch.setattr("apps.notifications.tasks.send_user_notification", fake_send_user_notification)

    count = send_new_books_digest()

    assert count == 1
    assert len(sent) == 1
    assert sent[0]["user"].id == user.id
    assert sent[0]["kind_code"] == NotificationKindCodes.NEW_BOOKS
    assert recent_book.id in sent[0]["payload"]["book_ids"]
    assert old_book.id not in sent[0]["payload"]["book_ids"]


@pytest.mark.django_db
def test_send_anniversary_books_notifications(monkeypatch):
    today = timezone.localdate()
    user = UserFactory(email="anniversary@example.com")

    matching_book = BookFactory(publication_date=datetime.date(today.year - 10, today.month, today.day))
    BookFactory(publication_date=datetime.date(today.year - 3, today.month, today.day))

    sent = []

    def fake_send_user_notification(**kwargs):
        sent.append(kwargs)
        NotificationLog.objects.create(
            user=kwargs["user"],
            kind_ref=NotificationKind.objects.get(code=kwargs["kind_code"]),
            payload=kwargs["payload"],
        )

    get_notification_kind(NotificationKindCodes.ANNIVERSARY)
    monkeypatch.setattr("apps.notifications.tasks.send_user_notification", fake_send_user_notification)

    count = send_anniversary_books_notifications()

    assert count == 1
    assert len(sent) == 1
    assert sent[0]["user"].id == user.id
    assert sent[0]["kind_code"] == NotificationKindCodes.ANNIVERSARY
    assert matching_book.id in sent[0]["payload"]["book_ids"]
    assert NotificationLog.objects.count() == 1
