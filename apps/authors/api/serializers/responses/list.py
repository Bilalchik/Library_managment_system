from rest_framework import serializers

from apps.authors.models import Author


class AuthorListResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = (
            "id",
            "first_name",
            "last_name",
            "date_of_birth",
            "date_of_death",
        )
