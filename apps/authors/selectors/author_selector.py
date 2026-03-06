from django.db.models import QuerySet

from apps.authors.models import Author


class AuthorSelector:
    @staticmethod
    def base_queryset() -> QuerySet[Author]:
        return Author.objects.all()
