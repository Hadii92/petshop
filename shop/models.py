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
    price = models.DecimalField(max_digits = 10, decimal_places = 2)
    count = models.PositiveIntegerField()

class Order(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    date = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete = models.CASCADE,related_name = 'items')
    product = models.ForeignKey(Product,on_delete = models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits = 10, decimal_places = 2)


