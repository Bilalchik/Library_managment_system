from django.contrib import admin

from apps.notifications.models import NotificationLog


@admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "kind", "sent_at")
    list_filter = ("kind_ref", "sent_at")
    search_fields = ("user__email", "kind_ref__code", "kind_ref__name")

    @admin.display(description="Kind")
    def kind(self, obj: NotificationLog):
        return obj.kind_ref.code
