from django.db import transaction

from apps.authors.models import Author


class AuthorService:
    @staticmethod
    @transaction.atomic
    def create_author(validated_data: dict) -> Author:
        return Author.objects.create(**validated_data)

    @staticmethod
    @transaction.atomic
    def update_author(instance: Author, validated_data: dict) -> Author:
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
