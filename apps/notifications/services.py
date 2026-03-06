from django.conf import settings
from django.core.mail import send_mail

from apps.notifications.models import NotificationLog
from apps.references.models import NotificationKind


def send_user_notification(*, user, kind_code: str, subject: str, message: str, payload: dict):
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=True,
    )

    kind_ref = NotificationKind.objects.filter(code=kind_code, is_active=True).first()
    if not kind_ref:
        raise ValueError(f"Notification kind '{kind_code}' does not exist or is inactive.")

    NotificationLog.objects.create(
        user=user,
        kind_ref=kind_ref,
        payload=payload,
    )
