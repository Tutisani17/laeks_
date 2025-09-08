from django.db import models

# Create your models here.
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Book(models.Model):
    author = models.ForeignKey(
        Author,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='books'
    )
    title = models.CharField(max_length=255)
    published_year = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title