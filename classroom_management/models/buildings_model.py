from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class Building(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    location = models.TextField(blank=True)
    lookup = models.CharField(max_length=100, blank=True, null=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    image = models.ImageField(upload_to="buildings/", blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        app_label = "classroom_management"
        unique_together = ("name", "lookup")


auditlog.register(Building)
