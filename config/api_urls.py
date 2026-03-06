from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.authors.api.views import AuthorViewSet
from apps.books.api.views import BookViewSet
from apps.favorites.api.views import FavoriteClearAPIView, FavoriteItemAPIView, FavoriteListAPIView
from apps.users.api.views import RegisterAPIView, LogoutAPIView

router = DefaultRouter()
router.register("authors", AuthorViewSet, basename="authors")
router.register("books", BookViewSet, basename="books")

urlpatterns = [
    path("auth/register/", RegisterAPIView.as_view(), name="auth-register"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/logout/", LogoutAPIView.as_view(), name="auth-logout"),
    path("favorites/", FavoriteListAPIView.as_view(), name="favorites-list"),
    path("favorites/clear/", FavoriteClearAPIView.as_view(), name="favorites-clear"),
    path("favorites/<int:book_id>/", FavoriteItemAPIView.as_view(), name="favorites-item"),
    path("", include(router.urls)),
]
