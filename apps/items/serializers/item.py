from rest_framework import serializers
from ..models.item import Item
from django.db import transaction
import logging

logger = logging.getLogger(__name__)


class CreateItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = Item
        fields = "__all__"


class RetrieveItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = Item
        fields = "__all__"


class UpdateItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = Item
        fields = ["name", "image", "price", "description", "status"]

    @transaction.atomic
    def update(self, instance, validated_data):
        old_image_name = None
        old_image_storage = None

        if "image" in validated_data and instance.image:
            old_image_name = instance.image.name
            old_image_storage = instance.image.storage

        instance = super().update(instance, validated_data)

        new_image_name = instance.image.name if instance.image else None

        if old_image_name and old_image_name != new_image_name:

            def delete_old_image():
                try:
                    old_image_storage.delete(old_image_name)
                except Exception:
                    logger.exception(
                        "Failed to delete old item image: %s",
                        old_image_name,
                    )

            transaction.on_commit(delete_old_image)

        return instance


class ReadItemSerializer(serializers.ModelSerializer):
    item_id = serializers.UUIDField(source="id", read_only=True)
    item_name = serializers.ReadOnlyField(source="name", read_only=True)
    storefront_id = serializers.UUIDField(
        source="storefront.id",
        read_only=True,
    )
    storefront_name = serializers.ReadOnlyField(source="storefront.name")
    status_id = serializers.ReadOnlyField(
        source="status.id",
        read_only=True,
    )
    status_name = serializers.ReadOnlyField(source="status.name")
    artisan_phone_number = serializers.CharField(
        source="storefront.artisan.user.phone_number", read_only=True
    )

    class Meta:
        model = Item
        fields = [
            "item_id",
            "item_name",
            "storefront_id",
            "storefront_name",
            "status_id",
            "status_name",
            "price",
            "image",
            "description",
            "artisan_phone_number",
        ]
