from django.contrib.auth.models import User
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=64)
    description = models.TextField()
    isActive = models.BooleanField(default=True)

class Company(models.Model):
    name = models.CharField(max_length=64)
    date_founded = models.DateField(auto_now_add=True)

    class CategoryType(models.IntegerChoices):
        SMALL = 1, 'Small'
        MEDIUM = 2, 'Medium'
        BIG = 3, 'Big'

    type = models.IntegerField(choices=CategoryType, default=CategoryType.SMALL)

class Supplement(models.Model):
    name = models.CharField(max_length=64)
    manufacturer = models.ForeignKey(to=Company, on_delete=models.CASCADE)
    description = models.TextField()
    category = models.ForeignKey(to=Category, on_delete=models.CASCADE)
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='images')
    price = models.FloatField()
    quantity = models.IntegerField()
