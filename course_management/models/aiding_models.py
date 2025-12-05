from django.db import models

from course_management.utils.constants.model_constants import (
    COURSE_RECOMMENDATION_CHOICES,
)
from study_on_campus.utils.common_classes import BaseModel
from auditlog.registry import auditlog
from django.core.validators import MinValueValidator


class CourseTypeManager(models.Manager):
    """Custom manager to return only external course types, ordered by 'order' field."""

    def get_queryset(self):
        return super().get_queryset().filter(is_internal=False).order_by("order")


class CourseType(BaseModel):
    type_name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Course Type Name",
        help_text="Full name of the course type (e.g., Core Course, Elective Course).",
    )
    type_code = models.CharField(
        max_length=3,
        unique=True,
        verbose_name="Course Type Code",
        help_text="Abbreviated code for the course type (e.g., COR, ELE). Must be unique.",
    )
    is_internal = models.BooleanField(
        default=False,
        verbose_name="Is Internal",
        help_text="Indicates whether this course type is internal to the institution.",
    )

    def __str__(self) -> str:
        return f"Course Type - {self.type_name} ({self.type_code})"

    objects = models.Manager()
    externals = CourseTypeManager()

    class Meta:
        verbose_name = "Course Type"
        verbose_name_plural = "Course Types"
        unique_together = ("type_name", "type_code")
        app_label = "course_management"


class CourseSemesterMapping(BaseModel):
    semester = models.ForeignKey(
        "curriculum_management.SemesterCurriculumCategoryCreditDistribution",
        on_delete=models.CASCADE,
        related_name="course_mapping",
        help_text="The semester and curriculum category this course is mapped to.",
    )
    course = models.ForeignKey(
        "course_management.CourseMaster",
        on_delete=models.CASCADE,
        verbose_name="Course",
        help_text="The course to which this semester mapping belongs.",
    )
    recommendation = models.CharField(
        max_length=20,
        choices=COURSE_RECOMMENDATION_CHOICES,
        default="RECOMMENDED",
        help_text="Level of recommendation for this course in the semester.",
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Order",
        help_text="Order of this course in the semester.",
    )

    def __str__(self):
        return f"{self.course.course_number} - {self.semester} ({self.get_recommendation_display()})"

    class Meta:
        unique_together = ("semester", "course")
        app_label = "course_management"


class BasketSemesterMapping(BaseModel):
    semester = models.ForeignKey(
        "curriculum_management.SemesterCurriculumCategoryCreditDistribution",
        on_delete=models.CASCADE,
        related_name="basket_mapping",
        help_text="The semester and curriculum category this basket is mapped to.",
    )
    basket = models.ForeignKey(
        "course_management.Basket",
        on_delete=models.CASCADE,
        verbose_name="Basket",
        help_text="The basket to which this semester mapping belongs.",
    )
    minimum_credits_required = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Minimum credits required for this basket in the semester.",
    )
    recommendation = models.CharField(
        max_length=20,
        choices=COURSE_RECOMMENDATION_CHOICES,
        default="RECOMMENDED",
        help_text="Level of recommendation for this basket in the semester.",
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Order",
        help_text="Order of this basket in the semester.",
    )

    def __str__(self):
        return f"{self.basket.basket_name} - {self.semester} ({self.get_recommendation_display()})"

    class Meta:
        unique_together = ("semester", "basket")
        app_label = "course_management"


auditlog.register(CourseSemesterMapping)
auditlog.register(BasketSemesterMapping)
auditlog.register(CourseType)
