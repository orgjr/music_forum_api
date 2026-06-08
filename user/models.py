from django.contrib.auth.models import AbstractBaseUser
from django.db import models

from user.manager import UserManager


# Create your models here.
class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email
