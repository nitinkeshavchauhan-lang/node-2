from auditlog.registry import auditlog
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class CurriculumCategoryCreditDistribution(BaseModel):
    curriculum = models.ForeignKey(
        "curriculum_management.Curriculum",
        on_delete=models.CASCADE,
        help_text="The curriculum to which this credit distribution applies.",
    )
    category = models.ForeignKey(
        "curriculum_management.Category",
        on_delete=models.CASCADE,
        help_text="The academic category (e.g., Humanities, Science) for which the credit distribution is defined.",
    )

    minimum_credits_required = models.PositiveBigIntegerField(
        validators=[MinValueValidator(0)],
        help_text="Minimum number of credits a student must earn in this category.",
    )

    maximum_credits_allowed = models.PositiveBigIntegerField(
        validators=[MinValueValidator(0)],
        help_text="Maximum number of credits a student can earn in this category.",
    )

    def clean(self):
        """
        Ensure that the minimum credits required does not exceed the maximum allowed.
        """

        if self.minimum_credits_required > self.maximum_credits_allowed:
            raise ValidationError(
                "Minimum credits cannot be greater than maximum credits."
            )

    def render(self):
        return self.__str__()

    def __str__(self):
        return f"{self.category.category_name} ({self.curriculum.curriculum_name}) → Min: {self.minimum_credits_required}, Max: {self.maximum_credits_allowed}"


class SemesterCurriculumCategoryCreditDistribution(BaseModel):
    semester = models.ForeignKey(
        "config_management.Semester",
        on_delete=models.CASCADE,
        help_text="The semester for which the category credit range is defined.",
    )
    category_credit_distribution = models.ForeignKey(
        "curriculum_management.CurriculumCategoryCreditDistribution",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    minimum_credits_required = models.PositiveBigIntegerField(
        validators=[MinValueValidator(0)],
        help_text="The parent credit distribution entry this semester-level detail belongs to.",
    )
    maximum_credits_allowed = models.PositiveBigIntegerField(
        validators=[MinValueValidator(0)],
        help_text="Maximum number of credits a student can earn in this category in the given semester.",
    )
    course_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        help_text="The type of course (e.g., Lab, Theory) for which the credit distribution is defined.",
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CourseType"},
    )
    recommendation = models.TextField(
        max_length=512,
        blank=True,
        null=True,
        help_text="Recommendation for the given semester.",
    )

    def clean(self):
        if self.maximum_credits_allowed < self.maximum_credits_allowed:
            raise ValidationError(
                "Minimum credits cannot be greater than maximum credits in the given semester."
            )

    def __str__(self):
        parts = []

        if self.category_credit_distribution:
            parts.append(f"{self.category_credit_distribution}")

        if self.semester:
            parts.append(f"{self.semester.semester_name}")

        parts.append(
            f"Min {self.minimum_credits_required}, Max {self.maximum_credits_allowed}"
        )

        return " - ".join(parts)


auditlog.register(CurriculumCategoryCreditDistribution)
auditlog.register(SemesterCurriculumCategoryCreditDistribution)
