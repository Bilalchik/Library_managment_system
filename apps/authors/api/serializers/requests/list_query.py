from rest_framework import serializers


class AuthorListQuerySerializer(serializers.Serializer):
    search = serializers.CharField(required=False, allow_blank=True)
    ordering = serializers.ChoiceField(
        choices=("last_name", "-last_name", "first_name", "-first_name"),
        required=False,
    )
