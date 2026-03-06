from rest_framework import serializers

from apps.authors.models import Author


class BookPartialUpdateRequestSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255, required=False)
    summary = serializers.CharField(required=False, allow_blank=True)
    isbn = serializers.CharField(max_length=13, required=False)
    authors = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all(), many=True, required=False)
    publication_date = serializers.DateField(required=False)

    genre = serializers.CharField(required=False)
    genre_code = serializers.CharField(required=False)
    genre_id = serializers.IntegerField(required=False)

    def validate_authors(self, value):
        if value is not None and not value:
            raise serializers.ValidationError("At least one author is required.")
        return value
