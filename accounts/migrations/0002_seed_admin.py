import os

from django.contrib.auth.hashers import make_password
from django.db import migrations

ADMIN_USER_ID = "HWAK9I47oGJ4O1ffY9Vg4id5siVL5UF5uGPNy9xrkao"


def seed_admin(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    User.objects.get_or_create(
        user_id=ADMIN_USER_ID,
        defaults={
            "idp": "github",
            "idp_user_id": "admin",
            "display_name": "Администратор",
            "system_role": "admin",
            "active": True,
            "is_staff": True,
            "is_superuser": True,
            "password": make_password(os.environ.get("ADMIN_PASSWORD", "admin")),
        },
    )


def unseed_admin(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    User.objects.filter(user_id=ADMIN_USER_ID).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_admin, unseed_admin),
    ]