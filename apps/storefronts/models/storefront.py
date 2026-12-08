from django.db import models
import uuid
from ...users.models.artisan import ArtisanProfile
from django.db.models.functions import Lower
from ...utils import storefront_image_upload_path


class Storefront(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    artisan = models.ForeignKey(
        ArtisanProfile, on_delete=models.CASCADE, related_name="storefronts"
    )
    name = models.CharField(max_length=225)
    image = models.ImageField(
        upload_to=storefront_image_upload_path, null=True, blank=True
    )
    date_added = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "storefronts"
        verbose_name = "storefront"
        verbose_name_plural = "storefronts"
        ordering = ["-date_added"]

        constraints = [
            models.UniqueConstraint(
                Lower("name"), name="unique_storefront_name_case_insensitive"
            ),
            models.UniqueConstraint(
                fields=["artisan"], name="unique_storefront_per_artisan"
            ),
        ]

    def __str__(self):
        return self.name
