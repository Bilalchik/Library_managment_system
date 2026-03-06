from django.db.models import F, Min, QuerySet

from apps.books.models import Book


class BookSelector:
    @staticmethod
    def base_queryset() -> QuerySet[Book]:
        return (
            Book.objects.all()
            .select_related("genre_ref")
            .prefetch_related("authors")
            .annotate(genre=F("genre_ref__code"))
            .annotate(author_last_name=Min("authors__last_name"))
            .distinct()
        )
