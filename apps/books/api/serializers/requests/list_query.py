from rest_framework import serializers


class BookListQuerySerializer(serializers.Serializer):
    search = serializers.CharField(required=False, allow_blank=True)
    author = serializers.IntegerField(required=False, min_value=1)
    genre = serializers.CharField(required=False, allow_blank=False)
    genre_id = serializers.IntegerField(required=False, min_value=1)
    publication_date_from = serializers.DateField(required=False)
    publication_date_to = serializers.DateField(required=False)
    ordering = serializers.ChoiceField(
        choices=(
            "publication_date",
            "-publication_date",
            "genre",
            "-genre",
            "author_last_name",
            "-author_last_name",
        ),
        required=False,
    )

    def validate(self, attrs):
        date_from = attrs.get("publication_date_from")
        date_to = attrs.get("publication_date_to")
        if date_from and date_to and date_from > date_to:
            raise serializers.ValidationError(
                {"publication_date_to": "publication_date_to must be greater than or equal to publication_date_from."}
            )
        return attrs
