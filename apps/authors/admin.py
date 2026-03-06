from django.contrib import admin

from apps.authors.models import Author


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "date_of_birth", "date_of_death")
    search_fields = ("first_name", "last_name")
