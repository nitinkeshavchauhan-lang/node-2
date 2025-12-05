from auditlog.registry import auditlog
from django.contrib.auth.models import User
from django.db import models

from study_on_campus.utils.common_classes import BaseModel
from study_on_campus.utils.common_managers import BaseManager


class Branch(BaseModel):
    """
    Model representing a Branch within a Department and Program.

    Attributes:
        branch (str): A text field to store branch information.
        department (ForeignKey): Reference to the related Department.
        branch_name (str): Name of the branch.
        program (ForeignKey): Reference to the related Program.
        title_one (str): Custom title field one.
        title_two (str): Custom title field two.
        title_three (str): Custom title field three.
    """

    branch_code = models.CharField(
        max_length=500, help_text="General branch information or code.", unique=True
    )
    department = models.ForeignKey(
        "user_management.Department",
        on_delete=models.CASCADE,
        related_name="department_branches",
        help_text="The department to which this branch belongs.",
    )
    branch_name = models.CharField(max_length=500, help_text="Name of the branch.")
    program = models.ForeignKey(
        "user_management.Program",
        on_delete=models.SET_NULL,
        null=True,
        related_name="program_branches",
        help_text="The program associated with this branch.",
    )
    title_one = models.CharField(
        max_length=500, help_text="First custom title for the branch."
    )
    title_two = models.CharField(
        max_length=500,
        help_text="Second custom title for the branch.",
        null=True,
        blank=True,
    )
    title_three = models.CharField(
        max_length=500,
        help_text="Third custom title for the branch.",
        null=True,
        blank=True,
    )
    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        """
        Return a string representation of the Branch instance.

        Combines program name, branch name, and department name.

        Returns:
            str: A string in the format "ProgramName-BranchName-DepartmentName".
        """
        string_representation = self.branch_name + "-" + self.department.department_name
        if self.program:
            string_representation = (
                string_representation + "-" + str(self.program.program_id)
            )
        return string_representation

    class Meta:
        app_label = "user_management"
        verbose_name = "Branch"
        verbose_name_plural = "Branches"


class BranchMember(BaseModel):
    """
    Represents a member within a specific branch.
    """

    branch = models.ForeignKey(
        "user_management.Branch",
        on_delete=models.CASCADE,
        help_text="The branch this member belongs to.",
    )
    member = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="branch_member",
        help_text="The user who is a member of the branch.",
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
        "user_management.BranchMembershipType",
        on_delete=models.CASCADE,
        related_name="branch_membership_types",
        help_text="Type of membership assigned to this member.",
    )

    objects = BaseManager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        return f"{self.member.username} - {self.membership_type.membership_type} - {self.branch.branch_name}"

    class Meta:
        app_label = "user_management"


auditlog.register(Branch)
auditlog.register(BranchMember)
