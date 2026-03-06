from django.db import models

from apps.references.models.base import AbstractReference


class NotificationKind(AbstractReference):
    class Meta(AbstractReference.Meta):
        db_table = "references_notification_kind"
        verbose_name = "Notification kind"
        verbose_name_plural = "Notification kinds"
        indexes = [models.Index(fields=["code", "is_active"])]
