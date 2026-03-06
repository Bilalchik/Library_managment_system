import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("references", "0002_seed_initial_data"),
        ("notifications", "0002_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="notificationlog",
            name="kind_ref",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name="notification_logs",
                to="references.notificationkind",
            ),
        ),
    ]
