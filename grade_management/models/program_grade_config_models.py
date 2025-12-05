from django.db import models
from study_on_campus.utils.common_classes import BaseModel
from auditlog.registry import auditlog
from grade_management.utils.constants.model_constants import (
    EXAM_TYPE_CHOICES,
    GRADE_TYPE_CHOICES,
)


class ProgramGradeConfig(BaseModel):
    program = models.ForeignKey(
        "user_management.Program",
        on_delete=models.CASCADE,
        related_name="grade_configs",
    )
    grade_type = models.CharField(max_length=50, choices=GRADE_TYPE_CHOICES)
    grade = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CourseGrades"},
        related_name="program_grade",
    )
    grade_points = models.IntegerField()
    is_pass_grade = models.BooleanField()
    allow_supplementary = models.BooleanField()
    allow_improvement = models.BooleanField()

    class Meta:
        app_label = "grade_management"
        verbose_name = "Program Grade Config"

    def __str__(self):
        return f"{self.program} -  {self.grade}"


class GradeImprovementConfig(BaseModel):
    program = models.ForeignKey(
        "user_management.Program",
        on_delete=models.CASCADE,
        related_name="grade_improvement_config",
    )
    exam_type = models.CharField(max_length=50, choices=EXAM_TYPE_CHOICES)
    max_grade_allowed = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CourseGrades"},
        related_name="max_grade_allowed",
    )


auditlog.register(ProgramGradeConfig)
auditlog.register(GradeImprovementConfig)
