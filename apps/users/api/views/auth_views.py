from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.api.serializers.requests import LogoutRequestSerializer, RegisterRequestSerializer
from apps.users.api.serializers.responses import RegisterResponseSerializer
from apps.users.models import User


class RegisterAPIView(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterRequestSerializer

    def post(self, request, *args, **kwargs):
        request_serializer = self.get_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        user = User.objects.create_user(**request_serializer.validated_data)
        response_serializer = RegisterResponseSerializer(user)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request_serializer = LogoutRequestSerializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        token = RefreshToken(request_serializer.validated_data["refresh"])
        token.blacklist()

        return Response({"detail": "Logged out successfully"}, status=status.HTTP_205_RESET_CONTENT)
