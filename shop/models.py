from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
ROLE_CHOICES = [
    ("US", "USER"),
    ("SL","SALESMAN")
]
# Create your models here.
class User(AbstractUser):
    role = models.CharField(max_length = 2, choices = ROLE_CHOICES, default = "US")
class Product(models.Model):
    salesman = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.PROTECT)
    title = models.CharField(max_length = 255)
    description = models.TextField()
    price = models.DecimalField(max_digits = 5, decimal_places = 2)
    count = models.PositiveIntegerField()

