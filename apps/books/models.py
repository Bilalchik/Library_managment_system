from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True)
    isbn = models.CharField(max_length=13, unique=True)
    authors = models.ManyToManyField("authors.Author", related_name="books")
    publication_date = models.DateField()
    genre_ref = models.ForeignKey(
        "references.Genre",
        on_delete=models.PROTECT,
        related_name="books",
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-publication_date", "title")
        indexes = [
            models.Index(fields=["title"]),
            models.Index(fields=["publication_date"]),
            models.Index(fields=["genre_ref"]),
        ]

    def __str__(self):
        return f"{self.title} ({self.isbn})"
