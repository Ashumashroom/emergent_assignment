from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from django.contrib.gis.db.models.functions import Distance
from apps.locations.models import CandidateLocation


def find_locations_within_radius(
    longitude: float,
    latitude: float,
    radius_km: float = 10.0,
):
    origin = Point(longitude, latitude, srid=4326)
    return (
        CandidateLocation.objects.filter(
            coordinates__distance_lte=(origin, D(km=radius_km))
        )
        .annotate(distance=Distance("coordinates", origin))
        .order_by("distance")
    )