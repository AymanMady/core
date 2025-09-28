from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import FileExtensionValidator
from utils.validator import validate_phone_number


class User(AbstractUser):
    phone_number = models.CharField(max_length=20, unique=True, validators=[validate_phone_number])
    avatar = models.ImageField(
        upload_to="uploads/users/avatars/",
        null=True, blank=True,
        default='uploads/users/avatars/default_avatar.jpg',
        validators=[FileExtensionValidator(['png','jpg','jpeg'])]
        )
    client = models.CharField(max_length=100, default="Bechir")

