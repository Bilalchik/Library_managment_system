from rest_framework import serializers

from apps.books.api.serializers.responses.list import AuthorShortResponseSerializer, GenreMetaSerializer
from apps.books.models import Book


class BookRetrieveResponseSerializer(serializers.ModelSerializer):
    authors = AuthorShortResponseSerializer(many=True, read_only=True)
    genre = serializers.CharField(source="genre_ref.code", read_only=True)
    genre_meta = GenreMetaSerializer(source="genre_ref", read_only=True)

    class Meta:
        model = Book
        fields = (
            "id",
            "title",
            "summary",
            "isbn",
            "authors",
            "publication_date",
            "genre",
            "genre_meta",
            "created_at",
            "updated_at",
        )
