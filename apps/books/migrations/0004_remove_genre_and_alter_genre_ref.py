import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("books", "0003_populate_genre_ref"),
    ]

    operations = [
        migrations.RemoveIndex(
            model_name="book",
            name="books_book_genre_4a7cdf_idx",
        ),
        migrations.RemoveField(
            model_name="book",
            name="genre",
        ),
        migrations.AlterField(
            model_name="book",
            name="genre_ref",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="books",
                to="references.genre",
            ),
        ),
    ]
