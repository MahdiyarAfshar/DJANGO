from django.db import models


# Create your models here.
class games(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    caption = models.TextField()
    gener = models.CharField(max_length=50)
