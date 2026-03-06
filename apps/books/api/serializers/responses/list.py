from rest_framework import serializers

from apps.books.models import Book


class GenreMetaSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    code = serializers.CharField(read_only=True)
    name = serializers.CharField(read_only=True)


class AuthorShortResponseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    first_name = serializers.CharField(read_only=True)
    last_name = serializers.CharField(read_only=True)


class BookListResponseSerializer(serializers.ModelSerializer):
    authors = AuthorShortResponseSerializer(many=True, read_only=True)
    genre = serializers.CharField(source="genre_ref.code", read_only=True)
    genre_meta = GenreMetaSerializer(source="genre_ref", read_only=True)

    class Meta:
        model = Book
        fields = (
            "id",
            "title",
            "isbn",
            "authors",
            "publication_date",
            "genre",
            "genre_meta",
        )
