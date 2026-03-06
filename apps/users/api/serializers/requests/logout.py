from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken


class LogoutRequestSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        token = attrs.get("refresh")
        try:
            RefreshToken(token)
        except Exception as exc:
            raise serializers.ValidationError({"detail": "Invalid or expired token"}) from exc
        return attrs
