from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Genre",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("code", models.CharField(max_length=64, unique=True)),
                ("name", models.CharField(max_length=128)),
                ("is_active", models.BooleanField(default=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={
                "verbose_name": "Genre",
                "verbose_name_plural": "Genres",
                "db_table": "references_genre",
                "ordering": ("sort_order", "name", "id"),
                "indexes": [models.Index(fields=["code", "is_active"], name="references_g_code_f7ce9d_idx")],
            },
        ),
        migrations.CreateModel(
            name="NotificationKind",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("code", models.CharField(max_length=64, unique=True)),
                ("name", models.CharField(max_length=128)),
                ("is_active", models.BooleanField(default=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={
                "verbose_name": "Notification kind",
                "verbose_name_plural": "Notification kinds",
                "db_table": "references_notification_kind",
                "ordering": ("sort_order", "name", "id"),
                "indexes": [models.Index(fields=["code", "is_active"], name="references_n_code_8524c5_idx")],
            },
        ),
    ]
