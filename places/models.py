from django.db import models
from tinymce.models import HTMLField


class Place(models.Model):
    title = models.CharField(max_length=200, unique=True)
    description_short = models.TextField(blank=True)
    description_long = HTMLField(blank=True)
    lng = models.FloatField()
    lat = models.FloatField()

    def __str__(self):
        return self.title


class Image(models.Model):
    place = models.ForeignKey(
        Place,
        on_delete=models.CASCADE,
        related_name='images',
    )
    image = models.ImageField(upload_to='places/')
    position = models.PositiveIntegerField(
        default=0,
        db_index=True,
    )

    class Meta:
        ordering = ['position', 'pk']

    def __str__(self):
        return f'{self.position} {self.place.title}'