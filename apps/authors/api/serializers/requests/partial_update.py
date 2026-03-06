from rest_framework import serializers


class AuthorPartialUpdateRequestSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=100, required=False)
    last_name = serializers.CharField(max_length=100, required=False)
    biography = serializers.CharField(required=False, allow_blank=True)
    date_of_birth = serializers.DateField(required=False)
    date_of_death = serializers.DateField(required=False, allow_null=True)
