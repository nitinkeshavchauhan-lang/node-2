from django.db import models
from study_on_campus.utils.common_classes import BaseModel
from grade_management.utils.constants.model_constants import (
    GRADE_IMPROVEMENT_APPROVAL_CHOICES,
)
from auditlog.registry import auditlog


class GradeImprovementOption(BaseModel):
    name = models.CharField(
        max_length=100,
    )
    description = models.TextField(blank=True, null=True)

    class Meta:
        app_label = "grade_management"
        verbose_name = "Grade Improvement Option"

    def __str__(self):
        return self.name


class GradeImprovementOptionDetails(BaseModel):
    provider = models.ForeignKey(
        "grade_management.GradeImprovementOption",
        on_delete=models.CASCADE,
        verbose_name="Provider",
        related_name="option_details",
    )
    course_number = models.CharField(max_length=20, blank=True, null=True)
    course_name = models.CharField(max_length=100, blank=True, null=True)
    duration = models.PositiveIntegerField(blank=True, null=True)
    course_credits = models.PositiveIntegerField(blank=True, null=True)
    final_score = models.PositiveIntegerField(blank=True, null=True)
    certificate_eligible = models.BooleanField()
    period = models.ForeignKey(
        "config_management.PeriodMaster",
        on_delete=models.SET_NULL,
        related_name="grade_improvement_period",
        blank=True,
        null=True,
    )


class GradeImprovement(BaseModel):
    student = models.ForeignKey(
        "registration_management.CourseBatchMember",
        on_delete=models.CASCADE,
        verbose_name="Student",
        related_name="grade_improvement",
    )
    grade_improvement_option = models.ForeignKey(
        "grade_management.GradeImprovementOption",
        on_delete=models.CASCADE,
        related_name="grade_improvement_record",
    )
    status = models.CharField(
        max_length=20, choices=GRADE_IMPROVEMENT_APPROVAL_CHOICES, default="PENDING"
    )

    class Meta:
        app_label = "grade_management"


auditlog.register(GradeImprovement)
auditlog.register(GradeImprovementOption)
auditlog.register(GradeImprovementOptionDetails)
