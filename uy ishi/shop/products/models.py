from django.db import models

# Create your models here.

from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255)
    price = models.FloatField()
    rating = models.FloatField()
    reviews = models.IntegerField()
    category = models.CharField(max_length=100)
    stock = models.IntegerField()
    description = models.TextField()
    image = models.CharField(max_length=500)

    def __str__(self):
        return self.title

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
