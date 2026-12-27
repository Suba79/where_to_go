from django.db import models
from tinymce.models import HTMLField


class Place(models.Model):
    title = models.CharField(
        verbose_name='Название места',
        max_length=200,
        unique=True,
    )
    description_short = models.TextField(
        verbose_name='Краткое описание',
        blank=True,
    )
    description_long = HTMLField(
        verbose_name='Подробное описание',
        blank=True,
    )
    lng = models.FloatField(verbose_name='Долгота')
    lat = models.FloatField(verbose_name='Широта')

    def __str__(self):
        return self.title


class Image(models.Model):
    place = models.ForeignKey(
        Place,
        verbose_name='Место',
        on_delete=models.CASCADE,
        related_name='images',
    )
    image = models.ImageField(
        verbose_name='Фотография',
        upload_to='places/',
    )
    position = models.PositiveIntegerField(
        verbose_name='Порядок показа',
        default=0,
        db_index=True,
    )

    class Meta:
        ordering = ['position', 'pk']

    def __str__(self):
        return f'{self.position} {self.place.title}'