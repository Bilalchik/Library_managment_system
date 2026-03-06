from django.db import models

from apps.references.models.base import AbstractReference


class Genre(AbstractReference):
    class Meta(AbstractReference.Meta):
        db_table = "references_genre"
        verbose_name = "Genre"
        verbose_name_plural = "Genres"
        indexes = [models.Index(fields=["code", "is_active"])]
