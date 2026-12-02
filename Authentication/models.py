from django.db import models

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    age = models.IntegerField(null=True,blank=True)
    user_roles = (
        (0,"Admin"),
        (1,"Manager"),
        (2,"Employee"),
    )
    role = models.IntegerField(choices=user_roles, default=0)