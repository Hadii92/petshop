from django.db import models
from django.contrib.auth.models import AbstractUser
ROLE_CHOICES = [
    ("US", "USER"),
    ("SL","SALESMAN")
]
# Create your models here.
class User(AbstractUser):
    role = models.CharField(max_length = 2, choices = ROLE_CHOICES, default = "US")
