from django.contrib import admin

from apps.references.models import Genre, NotificationKind


class ReferenceAdminMixin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "is_active", "sort_order")
    list_filter = ("is_active",)
    list_editable = ("sort_order", "is_active")
    search_fields = ("code", "name")
    ordering = ("sort_order", "name")


@admin.register(Genre)
class GenreAdmin(ReferenceAdminMixin):
    pass


@admin.register(NotificationKind)
class NotificationKindAdmin(ReferenceAdminMixin):
    pass
