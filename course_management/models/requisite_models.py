from django.db import models

from course_management.utils.constants.model_constants import REQUISITE_CATEGORY_CHOICES
from course_management.utils.constants.model_constants import REQUISITE_TYPE_CHOICES
from study_on_campus.utils.common_classes import BaseModel


class RequisiteGroup(BaseModel):
    requisite_group_name = models.CharField(max_length=100)
    requisite_type = models.CharField(max_length=3, choices=REQUISITE_TYPE_CHOICES)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="subgroups",
        on_delete=models.CASCADE,
    )
    category = models.CharField(
        max_length=15, choices=REQUISITE_CATEGORY_CHOICES, default="HARD"
    )

    class Meta:
        app_label = "course_management"
        verbose_name = "Requisite Group"
        verbose_name_plural = "Requisite Groups"

    def __str__(self):
        return f"{self.requisite_group_name}"


class RequisiteGroupCourse(BaseModel):
    """
    Links a course to a requisite group with an optional 'soft' flag.
    """

    group = models.ForeignKey(
        "course_management.RequisiteGroup",
        related_name="courses",
        on_delete=models.CASCADE,
    )
    requisite_course = models.ForeignKey(
        "course_management.CourseMaster", on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.requisite_course.course_number} in {self.group}"


class EquivalenceGroup(BaseModel):
    equivalence_group_name = models.CharField(max_length=100)
    equivalence_type = models.CharField(max_length=3, choices=REQUISITE_TYPE_CHOICES)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="subgroups",
        on_delete=models.CASCADE,
    )

    class Meta:
        app_label = "course_management"
        verbose_name = "Equivalence Group"
        verbose_name_plural = "Equivalence Groups"

    def __str__(self):
        return f"{self.equivalence_group_name}"


class EquivalenceGroupCourse(BaseModel):
    """
    Links a course to a prerequisite group with an optional 'soft' flag.
    """

    group = models.ForeignKey(
        "course_management.EquivalenceGroup",
        related_name="courses",
        on_delete=models.CASCADE,
    )
    equivalence_course = models.ForeignKey(
        "course_management.CourseMaster", on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.equivalence_course.course_number} in {self.group}"
