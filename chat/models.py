from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core.validators import RegexValidator
from .managers import UserManager

pakistani_phone_validator = RegexValidator(
    regex = r'^(?:\+92|0)?3[0-9]{9}$',
    message = "Phone number is required in the format: '+923XXXXXXXXX' or '03XXXXXXXXX' max 11 or 13 digits allowed."
)

# USER Model
class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=30)
    phone = models.CharField(
        max_length=13,
        unique=True,
        null=False,
        blank=False,
        validators=[pakistani_phone_validator]
        )
    password = models.CharField(max_length=128,null=False,blank=False)
    profile_picture = models.ImageField(upload_to='images/', null=True,blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = UserManager() # This links the custom user manager to this model

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return f"{self.name}, ({self.phone})"