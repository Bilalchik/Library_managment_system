from django.db import transaction
from rest_framework import serializers

from apps.books.models import Book
from apps.references.models import Genre


class BookService:
    @staticmethod
    def _resolve_genre(*, genre_id=None, genre_code=None, genre=None):
        requested_code = genre_code or genre

        if genre_id is None and not requested_code:
            raise serializers.ValidationError({"genre": "One of genre, genre_code, or genre_id is required."})

        base_qs = Genre.objects.filter(is_active=True)

        if genre_id is not None:
            genre_obj = base_qs.filter(id=genre_id).first()
            if not genre_obj:
                raise serializers.ValidationError({"genre_id": "Invalid or inactive genre_id."})
            if requested_code and genre_obj.code != requested_code:
                raise serializers.ValidationError(
                    {"genre": "genre_id and genre/genre_code refer to different genres."}
                )
            return genre_obj

        genre_obj = base_qs.filter(code=requested_code).first()
        if not genre_obj:
            raise serializers.ValidationError({"genre": "Invalid or inactive genre code."})
        return genre_obj

    @staticmethod
    @transaction.atomic
    def create_book(validated_data: dict) -> Book:
        authors = validated_data.pop("authors")
        genre_id = validated_data.pop("genre_id", None)
        genre_code = validated_data.pop("genre_code", None)
        legacy_genre = validated_data.pop("genre", None)

        genre_obj = BookService._resolve_genre(genre_id=genre_id, genre_code=genre_code, genre=legacy_genre)

        book = Book.objects.create(genre_ref=genre_obj, **validated_data)
        book.authors.set(authors)
        return book

    @staticmethod
    @transaction.atomic
    def update_book(instance: Book, validated_data: dict, *, partial: bool) -> Book:
        authors = validated_data.pop("authors", None)

        genre_id = validated_data.pop("genre_id", None)
        genre_code = validated_data.pop("genre_code", None)
        legacy_genre = validated_data.pop("genre", None)

        has_genre_input = any(value is not None for value in (genre_id, genre_code, legacy_genre))
        if has_genre_input:
            instance.genre_ref = BookService._resolve_genre(
                genre_id=genre_id,
                genre_code=genre_code,
                genre=legacy_genre,
            )
        elif not partial:
            raise serializers.ValidationError({"genre": "genre (or genre_code or genre_id) is required."})

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if authors is not None:
            instance.authors.set(authors)

        return instance
