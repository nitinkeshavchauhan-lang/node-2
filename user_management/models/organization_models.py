from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel
from study_on_campus.utils.common_managers import BaseManager


class Organization(BaseModel):
    """
    Model representing an organization entity within the system.

    Attributes:
        name (str): The name of the organization.
    """

    name = models.CharField(
        max_length=255, help_text="The official name of the organization."
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        """
        Returns the string representation of the organization.

        Returns:
            str: The name of the organization.
        """
        return self.name

    class Meta:
        app_label = "user_management"


auditlog.register(Organization)
