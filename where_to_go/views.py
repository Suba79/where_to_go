from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.templatetags.static import static

from places.models import Place


def index(request):
    places = Place.objects.all()
    features = []

    for place in places:
        features.append({
            'type': 'Feature',
            'geometry': {
                'type': 'Point',
                'coordinates': [place.lng, place.lat],
            },
            'properties': {
                'title': place.title,
                'placeId': place.pk,
                'detailsUrl': static('places/roofs24.json'),
            },
        })

    places_geojson = {
        'type': 'FeatureCollection',
        'features': features,
    }

    context = {
        'places_geojson': places_geojson,
    }

    return render(request, 'index.html', context)

def place_detail(request, place_id):
    place = get_object_or_404(Place, pk=place_id)
    return HttpResponse(
        place.title,
        content_type='text/plain; charset=utf-8',
    )