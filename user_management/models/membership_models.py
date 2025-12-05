from auditlog.registry import auditlog
from django.contrib.auth.models import Group
from django.db import models

from study_on_campus.utils.common_classes import BaseModel
from study_on_campus.utils.common_managers import BaseManager
from user_management.utils.constants.model_constants import MEMBERSHIP_TYPE_ID_CHOICES


class DepartmentMembershipType(BaseModel):
    """
    Model representing a membership type within the system.

    Attributes:
        membership_type (str): The name of the membership type.
        membership_type_id (int): An identifier for the membership type, selected from predefined choices.
        membership_type_auth_group (Group): The Django auth group associated with this membership type.
    """

    membership_type = models.CharField(
        max_length=255,
        help_text="Name of the membership type (e.g., Student, Faculty, Admin).",
    )
    membership_type_id = models.PositiveIntegerField(
        choices=MEMBERSHIP_TYPE_ID_CHOICES,
        help_text="Unique identifier for the membership type.",
    )
    membership_type_auth_group = models.OneToOneField(
        Group,
        on_delete=models.CASCADE,
        related_name="department_membership_type_auth_group",
        help_text="Auth group linked to this membership type.",
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        """
        Returns the string representation of the membership type.

        Returns:
            str: The name of the membership type.
        """
        return self.membership_type

    class Meta:
        app_label = "user_management"


class BranchMembershipType(BaseModel):
    """
    Model representing a membership type within the system.

    Attributes:
        membership_type (str): The name of the membership type.
        membership_type_id (int): An identifier for the membership type, selected from predefined choices.
        membership_type_auth_group (Group): The Django auth group associated with this membership type.
    """

    membership_type = models.CharField(
        max_length=255,
        help_text="Name of the membership type (e.g., Student, Faculty, Admin).",
    )
    membership_type_id = models.PositiveIntegerField(
        choices=MEMBERSHIP_TYPE_ID_CHOICES,
        help_text="Unique identifier for the membership type.",
    )
    membership_type_auth_group = models.OneToOneField(
        Group,
        on_delete=models.CASCADE,
        related_name="branch_membership_type_auth_group",
        help_text="Auth group linked to this membership type.",
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        """
        Returns the string representation of the membership type.

        Returns:
            str: The name of the membership type.
        """
        return self.membership_type

    class Meta:
        app_label = "user_management"


auditlog.register(DepartmentMembershipType)
auditlog.register(BranchMembershipType)
