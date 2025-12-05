from auditlog.registry import auditlog
from django.db import models
from django.db.models import PROTECT

from classroom_management.utils.constants.model_constants import FACILITY_STATUS_CHOICES
from classroom_management.utils.constants.model_constants import ROOM_SIZE_CHOICE
from classroom_management.utils.constants.model_constants import ROOM_STATUS_CHOICE
from classroom_management.utils.constants.model_constants import ROOM_TYPE_CHOICE
from study_on_campus.utils.common_classes import BaseModel


class Classroom(BaseModel):
    room_name = models.CharField(max_length=100)
    building = models.ForeignKey(
        "classroom_management.Building",
        on_delete=models.CASCADE,
        related_name="building_name",
    )
    floor = models.CharField(max_length=10)
    size = models.CharField(max_length=10, choices=ROOM_SIZE_CHOICE)
    seating_capacity = models.PositiveIntegerField()
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICE)
    status = models.CharField(
        max_length=20, choices=ROOM_STATUS_CHOICE, default="ACTIVE"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    # department = models.ForeignKey(Department,max_length = 100)
    department = models.ForeignKey(
        "user_management.Department",
        to_field="department_code",
        on_delete=PROTECT,
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.room_name

    class Meta:
        app_label = "classroom_management"


class ClassroomFacilities(BaseModel):
    facility = models.ForeignKey(
        "classroom_management.Facility", on_delete=PROTECT, related_name="facilities"
    )
    classroom = models.ForeignKey(
        "classroom_management.Classroom",
        on_delete=PROTECT,
        related_name="classroom_facilities",
    )

    status = models.CharField(
        max_length=30, choices=FACILITY_STATUS_CHOICES, default="WORKING"
    )

    class Meta:
        unique_together = ("facility", "classroom")
        app_label = "classroom_management"
        verbose_name = "Classroom Facility"
        verbose_name_plural = "Classroom Facilities"

    def __str__(self):
        return f"{self.facility.name} in {self.classroom.room_name} - {self.status}"


auditlog.register(Classroom)
auditlog.register(ClassroomFacilities)
