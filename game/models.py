from django.db import models


# Create your models here.
class games(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField(default=1)
    caption = models.TextField()
    gener = models.CharField(max_length=50)
    publish_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "new game"
        verbose_name_plural = "game hub"

    def __str__(self):
        return f"{self.title}, {self.price}"
