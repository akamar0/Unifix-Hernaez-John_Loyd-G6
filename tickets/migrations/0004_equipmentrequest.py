import django.core.validators
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("tickets", "0003_alter_supportticket_status_and_more"),
    ]

    operations = [
        migrations.CreateModel(
            name="EquipmentRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("request_number", models.CharField(editable=False, max_length=24, unique=True)),
                ("department", models.CharField(blank=True, max_length=120)),
                ("item", models.CharField(choices=[("HDMI_CABLE", "HDMI cable"), ("TV_REMOTE", "TV remote"), ("WIFI_ROUTER", "WiFi router"), ("MONITOR", "Monitor"), ("PROJECTOR", "Projector"), ("OTHER", "Other")], max_length=20)),
                ("other_item", models.CharField(blank=True, max_length=120)),
                ("quantity", models.PositiveSmallIntegerField(default=1, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(20)])),
                ("purpose", models.TextField(validators=[django.core.validators.MinLengthValidator(10)])),
                ("status", models.CharField(choices=[("PENDING", "Pending review"), ("APPROVED", "Approved"), ("REJECTED", "Rejected"), ("RETURNED", "Returned")], default="PENDING", max_length=12)),
                ("admin_response", models.TextField(blank=True)),
                ("reviewed_at", models.DateTimeField(blank=True, null=True)),
                ("returned_at", models.DateTimeField(blank=True, null=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("requester", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="equipment_requests", to=settings.AUTH_USER_MODEL)),
                ("reviewed_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="reviewed_equipment_requests", to=settings.AUTH_USER_MODEL)),
                ("returned_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="returned_equipment_requests", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ("-created_at",)},
        ),
        migrations.AddIndex(
            model_name="equipmentrequest",
            index=models.Index(fields=["status", "created_at"], name="equip_status_created_idx"),
        ),
        migrations.AddIndex(
            model_name="equipmentrequest",
            index=models.Index(fields=["requester", "created_at"], name="equip_requester_created_idx"),
        ),
    ]
