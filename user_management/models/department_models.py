from auditlog.registry import auditlog
from django.contrib.auth.models import User
from django.db import models

from study_on_campus.utils.common_classes import BaseModel
from study_on_campus.utils.common_managers import BaseManager
from user_management.utils.constants.model_constants import DEPARTMENT_TYPE_CHOICES


class Department(BaseModel):
    """
    Represents a department within an organization.
    """

    department_code = models.CharField(
        max_length=255,
        help_text="Unique code for the department (e.g., CSE).",
        unique=True,
    )
    department_name = models.CharField(
        max_length=255, help_text="Name of the department (e.g., Computer Science)."
    )
    department_type = models.PositiveIntegerField(
        choices=DEPARTMENT_TYPE_CHOICES, help_text="Type/category of the department."
    )
    organization = models.ForeignKey(
        "user_management.Organization",
        on_delete=models.CASCADE,
        related_name="departments",
        help_text="Organization to which this department belongs.",
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        return f"{self.department_name}-{self.department_code}-{self.organization.name}"

    class Meta:
        app_label = "user_management"


class DepartmentMember(BaseModel):
    """
    Represents a member within a specific department.
    """

    department = models.ForeignKey(
        "user_management.Department",
        on_delete=models.CASCADE,
        help_text="The department this member belongs to.",
    )
    member = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="department_member",
        help_text="The user who is a member of the department.",
    )
    membership_start_date = models.DateTimeField(
        help_text="Date and time when the membership started."
    )
    membership_end_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Date and time when the membership ended (if applicable).",
    )
    membership_type = models.ForeignKey(
        "user_management.DepartmentMembershipType",
        on_delete=models.CASCADE,
        related_name="department_membership_types",
        help_text="Type of membership assigned to this member.",
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        return f"{self.member.username} - {self.membership_type.membership_type} - {self.department.department_name}"

    class Meta:
        app_label = "user_management"


auditlog.register(Department)
auditlog.register(DepartmentMember)
