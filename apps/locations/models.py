from django.contrib.gis.db import models


class CandidateLocation(models.Model):
    name = models.CharField(max_length=255)
    region_code = models.CharField(max_length=64, db_index=True)
    country = models.CharField(max_length=100)
    coordinates = models.PointField(srid=4326, geography=True)
    avg_commercial_rent_usd = models.DecimalField(
        max_digits=10, decimal_places=2, default=0
    )
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.region_code})"