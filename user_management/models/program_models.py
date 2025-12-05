from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel
from study_on_campus.utils.common_managers import BaseManager


class Program(BaseModel):
    """
    Model representing an academic Program.

    Attributes:
        program_id (str): Unique identifier for the program.
        program_name (str): Name of the program.
        description (str): Detailed description of the program.
    """

    program_id = models.CharField(
        max_length=500, help_text="Unique identifier for the program.", unique=True
    )
    program_name = models.CharField(
        max_length=500, help_text="Name of the academic program."
    )
    description = models.TextField(help_text="Detailed description about the program.")
    organization = models.ForeignKey(
        "user_management.Organization",
        on_delete=models.CASCADE,
        related_name="programs",
        help_text="The organization to which this program belongs.",
    )
    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        """
        Return a string representation of the Program instance.

        Combines program name and program ID for easy identification.

        Returns:
            str: A string in the format "ProgramName-ProgramID".
        """
        string_representation = self.program_name + "-" + self.program_id
        return string_representation

    class Meta:
        app_label = "user_management"


auditlog.register(Program)
