from django.db import models

from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('owner',"Owner"),
        ("viewer","viewer")
    ]
    role = models.CharField(max_length=250, choices=ROLE_CHOICES)
