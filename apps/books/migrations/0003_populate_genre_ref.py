from django.db import migrations


def forward_populate_genre_ref(apps, schema_editor):
    Book = apps.get_model("books", "Book")
    Genre = apps.get_model("references", "Genre")

    genre_map = {genre.code: genre.id for genre in Genre.objects.all()}
    fallback_id = genre_map.get("other")

    books_to_update = []
    for book in Book.objects.all():
        target_id = genre_map.get(getattr(book, "genre", None), fallback_id)
        if target_id:
            book.genre_ref_id = target_id
            books_to_update.append(book)

    if books_to_update:
        Book.objects.bulk_update(books_to_update, ["genre_ref"])


def backward_noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("books", "0002_add_genre_ref"),
    ]

    operations = [
        migrations.RunPython(forward_populate_genre_ref, backward_noop),
    ]
