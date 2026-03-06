from rest_framework import serializers

from apps.authors.models import Author


class AuthorRetrieveResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = (
            "id",
            "first_name",
            "last_name",
            "biography",
            "date_of_birth",
            "date_of_death",
        )
