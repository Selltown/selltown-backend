from pathlib import Path
from uuid import uuid4
from django.conf import settings


def format_wait_time(seconds):
    seconds = int(seconds)

    if seconds < 60:
        return f"{seconds} second{'s' if seconds != 1 else ''}"

    minutes = seconds // 60

    if minutes < 60:
        return f"{minutes} minute{'s' if minutes != 1 else ''}"

    hours = minutes // 60
    remaining_minutes = minutes % 60

    if remaining_minutes == 0:
        return f"{hours} hour{'s' if hours != 1 else ''}"

    return (
        f"{hours} hour{'s' if hours != 1 else ''} "
        f"{remaining_minutes} minute{'s' if remaining_minutes != 1 else ''}"
    )


def storefront_image_upload_path(instance, filename):
    extension = Path(filename).suffix.lower()
    unique_filename = f"{uuid4().hex}{extension}"

    environment = settings.DEPLOYMENT_ENVIRONMENT

    return f"{environment}/storefronts/{unique_filename}"


def item_image_upload_path(instance, filename):
    extension = Path(filename).suffix.lower()
    unique_filename = f"{uuid4().hex}{extension}"

    environment = settings.DEPLOYMENT_ENVIRONMENT

    return f"{environment}/items/{unique_filename}"


def delete_cloudinary_image(image):
    if image:
        image.delete(save=False)
