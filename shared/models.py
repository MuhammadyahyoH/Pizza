from django.db import models
from django.db.models.fields import CharField


class Banner(models.Model):
    image = models.ImageField(upload_to='banner/')
    discount = models.PositiveSmallIntegerField(default=1)
    title = models.CharField(max_length=64)
    info = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
