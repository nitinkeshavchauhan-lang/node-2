import uuid

from auditlog.registry import auditlog
from django.db import models

from classroom_management.utils.constants.model_constants import BOOKING_REQUEST_CHOICE
from classroom_management.utils.constants.model_constants import BOOKING_STATUS_CHOICE
from study_on_campus.utils.common_classes import BaseModel


class BookingRequest(BaseModel):
    request_id = models.UUIDField(default=uuid.uuid4, editable=False, db_index=True)
    booked_by = models.ForeignKey(
        "user_management.DepartmentMember",
        on_delete=models.CASCADE,
        max_length=100,
        related_name="requested_bookings",
    )
    department = models.ForeignKey(
        "user_management.Department", on_delete=models.CASCADE, max_length=100
    )
    request_type = models.CharField(max_length=30, choices=BOOKING_REQUEST_CHOICE)
    preferred_room = models.ForeignKey(
        "classroom_management.Classroom",
        on_delete=models.SET_NULL,
        null=True,
        related_name="preferred_classRoom",
    )
    capacity_required = models.PositiveIntegerField()
    purpose = models.TextField()
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    booking_request_status = models.CharField(
        max_length=20, choices=BOOKING_STATUS_CHOICE, default="Pending"
    )
    approved_by = models.ForeignKey(
        "user_management.DepartmentMember",
        on_delete=models.CASCADE,
        max_length=100,
        null=True,
        blank=True,
        related_name="approved_bookings",
    )

    class Meta:
        app_label = "classroom_management"


auditlog.register(BookingRequest)
