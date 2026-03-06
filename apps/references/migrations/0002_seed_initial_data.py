from django.db import migrations


def seed_reference_data(apps, schema_editor):
    Genre = apps.get_model("references", "Genre")
    NotificationKind = apps.get_model("references", "NotificationKind")

    genres = [
        ("fiction", "Fiction", 10),
        ("non_fiction", "Non-fiction", 20),
        ("science", "Science", 30),
        ("history", "History", 40),
        ("fantasy", "Fantasy", 50),
        ("biography", "Biography", 60),
        ("drama", "Drama", 70),
        ("other", "Other", 99),
    ]
    for code, name, sort_order in genres:
        Genre.objects.update_or_create(
            code=code,
            defaults={"name": name, "sort_order": sort_order, "is_active": True},
        )

    notification_kinds = [
        ("new_books", "New books digest", 10),
        ("anniversary", "Anniversary books", 20),
    ]
    for code, name, sort_order in notification_kinds:
        NotificationKind.objects.update_or_create(
            code=code,
            defaults={"name": name, "sort_order": sort_order, "is_active": True},
        )


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("references", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_reference_data, noop_reverse),
    ]
