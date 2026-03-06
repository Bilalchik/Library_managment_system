from django.db import models


class NotificationLog(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, related_name="notification_logs")
    kind_ref = models.ForeignKey(
        "references.NotificationKind",
        on_delete=models.PROTECT,
        related_name="notification_logs",
        db_index=True,
    )
    payload = models.JSONField(default=dict, blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-sent_at",)

    @property
    def kind(self) -> str:
        return self.kind_ref.code

    def __str__(self):
        return f"{self.user.email} - {self.kind_ref.code}"
