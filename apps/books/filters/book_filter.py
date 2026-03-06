import django_filters

from apps.books.models import Book


class BookFilter(django_filters.FilterSet):
    author = django_filters.NumberFilter(field_name="authors__id")
    genre = django_filters.CharFilter(field_name="genre_ref__code")
    genre_id = django_filters.NumberFilter(field_name="genre_ref__id")
    publication_date_from = django_filters.DateFilter(field_name="publication_date", lookup_expr="gte")
    publication_date_to = django_filters.DateFilter(field_name="publication_date", lookup_expr="lte")

    class Meta:
        model = Book
        fields = [
            "author",
            "genre",
            "genre_id",
            "publication_date_from",
            "publication_date_to",
        ]
