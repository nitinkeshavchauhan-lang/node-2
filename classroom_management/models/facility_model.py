from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class Facility(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        app_label = "classroom_management"
        verbose_name = "Facility"
        verbose_name_plural = "Facilities"


auditlog.register(Facility)
