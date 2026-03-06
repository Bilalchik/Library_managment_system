from django.db import migrations


def forward_populate_kind_ref(apps, schema_editor):
    NotificationLog = apps.get_model("notifications", "NotificationLog")
    NotificationKind = apps.get_model("references", "NotificationKind")

    kind_map = {kind.code: kind.id for kind in NotificationKind.objects.all()}

    logs_to_update = []
    for log in NotificationLog.objects.all():
        target_id = kind_map.get(getattr(log, "kind", None))
        if target_id:
            log.kind_ref_id = target_id
            logs_to_update.append(log)

    if logs_to_update:
        NotificationLog.objects.bulk_update(logs_to_update, ["kind_ref"])


def backward_noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("notifications", "0003_add_kind_ref"),
    ]

    operations = [
        migrations.RunPython(forward_populate_kind_ref, backward_noop),
    ]
