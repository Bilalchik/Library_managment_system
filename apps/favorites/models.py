from django.db import models


class Favorite(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, related_name="favorites")
    book = models.ForeignKey("books.Book", on_delete=models.CASCADE, related_name="favorited_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "book"], name="unique_user_book_favorite"),
        ]
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.user.email} -> {self.book.title}"
