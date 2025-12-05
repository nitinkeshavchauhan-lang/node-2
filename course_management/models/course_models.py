from django.core.validators import MinValueValidator
from django.db import models

from course_management.utils.constants.model_constants import COURSE_STATUS_CHOICES
from study_on_campus.utils.common_classes import BaseModel
from auditlog.registry import auditlog


class CourseMaster(BaseModel):
    course_number = models.CharField(
        max_length=10,
        help_text="Alphanumeric course number (e.g., CS2400, HS3002A).",
        unique=True,
    )
    course_name = models.CharField(
        max_length=255,
        help_text="Name of the course (e.g., Flight Mechanics I).",
    )
    course_description = models.TextField(
        help_text="Detailed description of the course.",
        blank=True,
        null=True,
    )
    course_content = models.TextField(
        help_text="Detailed description of the course.",
        blank=True,
        null=True,
    )

    text_books = models.TextField(
        help_text="Primary textbooks used in the course.",
        blank=True,
        null=True,
    )
    reference_books = models.TextField(
        help_text="Additional reference books for the course.",
        blank=True,
        null=True,
    )

    department = models.ForeignKey(
        "user_management.Department",
        on_delete=models.CASCADE,
        help_text="Department offering the course.",
    )
    ctf_course_category = models.ForeignKey(
        "curriculum_management.Category",
        on_delete=models.SET_NULL,
        null=True,
        help_text="Category of the course (e.g., Engineering, Humanities).",
    )
    outside_department_course_category = models.ManyToManyField(
        "curriculum_management.Category",
        blank=True,
        help_text="Category of the course (e.g., Engineering, Humanities).",
        related_name="outside_department_course_category",
    )

    status = models.CharField(
        max_length=20,
        choices=COURSE_STATUS_CHOICES,
        default="New",
        editable=False,
        help_text="Indicates whether the course is new or modified.",
    )

    lab = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        blank=True,
        null=True,
        help_text="Lecture credits (new structure).",
    )
    theory = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        blank=True,
        null=True,
        help_text="Tutorial credits (new structure).",
    )
    practical = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        blank=True,
        null=True,
        help_text="Practical credits (new structure).",
    )
    extended_tutorial = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        blank=True,
        null=True,
        help_text="Extended tutorial credits (new structure).",
    )
    outside_class_hours = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        blank=True,
        null=True,
        help_text="Number of outside study hours expected for this course.",
    )
    total_hours_per_week = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        blank=True,
        null=True,
        help_text="Total contact hours for the course.",
    )
    total_credits = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        blank=True,
        null=True,
        help_text="Total credits for the course (new structure).",
    )
    course_type = models.ForeignKey(
        "course_management.CourseType",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        help_text="Type of the course (e.g., Lab, Theory).",
    )

    offered_for = models.TextField(blank=True, null=True)
    is_pass_fail_course = models.BooleanField(
        default=False,
        help_text="Whether the course is Pass/Fail.",
    )
    submission_date = models.DateTimeField(
        help_text="Date the course proposal was submitted.",
        blank=True,
        null=True,
    )

    approval_date = models.DateTimeField(
        help_text="Date when the course was approved.",
        blank=True,
        null=True,
    )
    withdrawal_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Withdrawal date if the course is discontinued.",
    )
    date_of_approval_by_dcc = models.DateTimeField(
        help_text="Date when approved by the DCC.",
        blank=True,
        null=True,
    )
    date_of_approval_by_bac = models.DateTimeField(
        help_text="Date when approved by the BAC.",
        blank=True,
        null=True,
    )
    to_take_effect_from = models.DateTimeField(
        help_text="Effective start date for the course.",
        blank=True,
        null=True,
    )

    course_hard_prerequisite = models.ForeignKey(
        "course_management.RequisiteGroup",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="hard_requisite_groups",
    )
    course_soft_prerequisite = models.ForeignKey(
        "course_management.RequisiteGroup",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="soft_requisite_groups",
    )
    course_corequisite = models.ForeignKey(
        "course_management.RequisiteGroup",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="corequisite_groups",
    )
    course_equivalence = models.ForeignKey(
        "course_management.EquivalenceGroup",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="equivalence_groups",
    )
    is_offered = models.BooleanField(
        default=False,
        help_text="Whether the course is offered.",
    )

    def __str__(self):
        return f"{self.course_number} - {self.course_name}"

    class Meta:
        unique_together = ["course_number", "course_name", "department"]
        app_label = "course_management"
        verbose_name = "Course Master"
        verbose_name_plural = "Course Masters"
        ordering = ["course_number"]


class Basket(BaseModel):
    basket_name = models.CharField(
        max_length=255,
        help_text="Name of the basket (e.g., Engineering, Humanities).",
        unique=True,
    )
    courses = models.ManyToManyField(
        "course_management.CourseMaster",
        help_text="Courses included in this basket.",
    )
    minimum_credits_required = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Minimum credits required for this basket.",
    )
    maximum_credits_required = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Maximum credits allowed for this basket.",
    )
    minimum_courses_required = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        help_text="Minimum number of courses required to be completed for this basket.",
    )
    basket_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        limit_choices_to={"combo_name": "BasketType"},
        related_name="basket_type",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Type of the basket (e.g., Honors, Regular).",
    )

    def __str__(self):
        return f"{self.basket_name} (Min: {self.minimum_credits_required}, Max: {self.maximum_credits_required})"


auditlog.register(Basket)
auditlog.register(CourseMaster)
