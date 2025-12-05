from django.db import models
from django.db.models import UniqueConstraint
from study_on_campus.utils.common_classes import BaseModel
from auditlog.registry import auditlog


class GradeCutoff(BaseModel):
    """
    Cutoff for a (section, program, grade).
    'grade' here points to ProgramGradeConfig, which defines the program, grade_type, and grade itself.
    """

    section = models.ForeignKey(
        "registration_management.CourseBatch",
        on_delete=models.CASCADE,
        related_name="grade_cutoffs",
        verbose_name="Section",
    )
    grade = models.ForeignKey(
        "grade_management.ProgramGradeConfig",
        on_delete=models.SET_NULL,
        related_name="grade_cutoffs",
        verbose_name="Grade",
        help_text="Select the grade configuration belonging to this program.",
        blank=True,
        null=True,
    )
    cutoff = models.FloatField(verbose_name="Cutoff Percentage")

    class Meta:
        app_label = "grade_management"
        verbose_name = "Grade Cutoff"
        constraints = [
            UniqueConstraint(
                fields=["section", "grade"],
                name="unique_cutoff_per_section_program_grade",
            )
        ]

    def __str__(self):
        return f"{self.section} - {self.grade.grade if self.grade else 'N/A'} ({self.cutoff}%)"


auditlog.register(GradeCutoff)
