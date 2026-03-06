from rest_framework import serializers

from apps.favorites.models import Favorite


class FavoriteBookSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(read_only=True)
    isbn = serializers.CharField(read_only=True)
    publication_date = serializers.DateField(read_only=True)
    genre = serializers.CharField(source="genre_ref.code", read_only=True)
    genre_meta = serializers.SerializerMethodField()

    def get_genre_meta(self, obj):
        return {
            "id": obj.genre_ref.id,
            "code": obj.genre_ref.code,
            "name": obj.genre_ref.name,
        }


class FavoriteListResponseSerializer(serializers.ModelSerializer):
    book = FavoriteBookSerializer(read_only=True)

    class Meta:
        model = Favorite
        fields = ("id", "book", "created_at")
