from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.books.models import Book
from apps.favorites.api.serializers.requests import (
    FavoriteAddRequestSerializer,
    FavoriteClearRequestSerializer,
    FavoriteDeleteRequestSerializer,
)
from apps.favorites.api.serializers.responses import FavoriteListResponseSerializer
from apps.favorites.models import Favorite


class FavoriteListAPIView(generics.ListAPIView):
    serializer_class = FavoriteListResponseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Favorite.objects.filter(user=self.request.user)
            .select_related("book", "book__genre_ref")
            .prefetch_related("book__authors")
        )


class FavoriteItemAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, book_id: int):
        request_serializer = FavoriteAddRequestSerializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        book = get_object_or_404(Book, pk=book_id)
        favorite, created = Favorite.objects.get_or_create(user=request.user, book=book)

        response_serializer = FavoriteListResponseSerializer(favorite)
        if created:
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        return Response(response_serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, book_id: int):
        request_serializer = FavoriteDeleteRequestSerializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        favorite = Favorite.objects.filter(user=request.user, book_id=book_id).first()
        if not favorite:
            return Response({"detail": "Book is not in favorites."}, status=status.HTTP_404_NOT_FOUND)

        favorite.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class FavoriteClearAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        request_serializer = FavoriteClearRequestSerializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        deleted, _ = Favorite.objects.filter(user=request.user).delete()
        return Response({"detail": f"Removed {deleted} favorite records."}, status=status.HTTP_200_OK)
