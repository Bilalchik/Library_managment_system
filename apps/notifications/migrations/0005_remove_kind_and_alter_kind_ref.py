import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("notifications", "0004_populate_kind_ref"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="notificationlog",
            name="kind",
        ),
        migrations.AlterField(
            model_name="notificationlog",
            name="kind_ref",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="notification_logs",
                to="references.notificationkind",
            ),
        ),
    ]
