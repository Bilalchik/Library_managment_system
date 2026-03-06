from rest_framework import serializers


class AuthorCreateRequestSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=100)
    last_name = serializers.CharField(max_length=100)
    biography = serializers.CharField(required=False, allow_blank=True, default="")
    date_of_birth = serializers.DateField()
    date_of_death = serializers.DateField(required=False, allow_null=True)
