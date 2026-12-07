from django.db import models
import uuid
# Create your models here.

class File(models.Model):
    class Status(models.TextChoices):
        READY = "READY", "Ready"
        EXPIRED = "EXPIRED", "Expired"
        DELETING = "DELETING", "Deleting"
        DELETED = "DELETED", "Deleted"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    original_name = models.CharField(max_length=255)
    storage_key = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
    )

    size = models.PositiveBigIntegerField()

    download_token_hash = models.CharField(
        max_length=64,
        unique=True,
    )
    delete_token_hash = models.CharField(
        max_length=64,
        unique=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.READY,
    )

    max_downloads = models.PositiveIntegerField(
        null=True,
        blank=True,
    )
    download_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.original_name
