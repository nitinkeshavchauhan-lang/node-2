from django.db import models

from slotbook_management.utils.constants.model_constants import SLOT_DAY_CHOICES
from study_on_campus.utils.common_classes import BaseModel


class SlotMaster(BaseModel):
    slot_name = models.CharField(
        max_length=5,
        unique=True,
        verbose_name="Slot name",
        help_text="Unique slot name (e.g., A, B1, C2).",
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.slot_name

    class Meta:
        app_label = "slotbook_management"


class SlotTiming(BaseModel):
    slot = models.ForeignKey(
        SlotMaster, on_delete=models.CASCADE, related_name="timings"
    )
    slot_day = models.CharField(max_length=10, choices=SLOT_DAY_CHOICES)
    slot_start_time = models.TimeField()
    slot_end_time = models.TimeField()
    slot_duration = models.DurationField()

    def __str__(self):
        return f"{self.slot.slot_name} - {self.slot_day} ({self.slot_start_time} - {self.slot_end_time})"

    class Meta:
        app_label = "slotbook_management"
        unique_together = ("slot", "slot_day", "slot_start_time")
