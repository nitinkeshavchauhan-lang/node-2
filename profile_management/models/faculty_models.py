from django.contrib.auth.models import User
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class FacultyMaster(BaseModel):
    employee_id = models.CharField(max_length=100)
    faculty_code = models.CharField(max_length=100, unique=True)
    department_code = models.ForeignKey(
        "user_management.Department",
        on_delete=models.SET_NULL,
        to_field="department_code",
        null=True,
    )
    user = models.ForeignKey(
        User,
        to_field="username",
        on_delete=models.CASCADE,
        limit_choices_to={"groups__name": "Faculty"},
        related_name="faculty",
    )
    area_of_specialization = models.TextField(blank=True, null=True)
    icsr_faculty_code = models.CharField(max_length=100)

    def __str__(self):
        string_representation = self.employee_id + "-" + self.user.first_name
        return string_representation

    class Meta:
        app_label = "profile_management"
