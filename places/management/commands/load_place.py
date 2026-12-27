from pathlib import Path
from urllib.parse import urlparse

import requests
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from places.models import Image, Place


class Command(BaseCommand):
    help = 'Load a place and its images from a JSON URL'

    def add_arguments(self, parser):
        parser.add_argument('url', type=str)

    def handle(self, *args, **options):
        url = options['url']

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            place_payload = response.json()

            title = place_payload['title']

            if Place.objects.filter(
                title=title,
                images__isnull=False,
            ).exists():
                self.stdout.write(
                    f'Place already exists: {title}'
                )
                return

            defaults = {
                'short_description': place_payload['description_short'],
                'long_description': place_payload['description_long'],
                'lng': float(place_payload['coordinates']['lng']),
                'lat': float(place_payload['coordinates']['lat']),
            }

            downloaded_images = []

            for image_url in place_payload['imgs']:
                image_response = requests.get(
                    image_url,
                    timeout=30,
                )
                image_response.raise_for_status()

                filename = Path(urlparse(image_url).path).name

                downloaded_images.append(
                    (filename, image_response.content)
                )

        except (requests.RequestException, KeyError, ValueError, TypeError) as error:
            raise CommandError(str(error)) from error

        with transaction.atomic():
            place, _ = Place.objects.get_or_create(
                title=title,
                defaults=defaults,
            )

            if place.images.exists():
                return

            for position, (filename, content) in enumerate(
                downloaded_images,
                start=1,
            ):
                image = Image(
                    place=place,
                    position=position,
                )

                image.image.save(
                    filename,
                    ContentFile(content),
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'Loaded: {place.title}'
            )
        )