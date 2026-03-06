from django.contrib import admin

from apps.books.models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "isbn", "publication_date", "genre_display")
    search_fields = ("title", "isbn", "genre_ref__name", "genre_ref__code")
    list_filter = ("genre_ref", "publication_date")

    @admin.display(description="Genre")
    def genre_display(self, obj: Book):
        return obj.genre_ref.name
