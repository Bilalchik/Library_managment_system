from rest_framework import serializers

from apps.authors.models import Author


class BookCreateRequestSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    summary = serializers.CharField(required=False, allow_blank=True, default="")
    isbn = serializers.CharField(max_length=13)
    authors = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all(), many=True)
    publication_date = serializers.DateField()

    # Backward compatibility + new formats
    genre = serializers.CharField(required=False)
    genre_code = serializers.CharField(required=False)
    genre_id = serializers.IntegerField(required=False)

    def validate_authors(self, value):
        if not value:
            raise serializers.ValidationError("At least one author is required.")
        return value

    def validate(self, attrs):
        if not any(key in attrs for key in ("genre", "genre_code", "genre_id")):
            raise serializers.ValidationError(
                {"genre": "One of genre, genre_code, or genre_id is required."}
            )
        return attrs
