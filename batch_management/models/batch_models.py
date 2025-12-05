from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class Batch(BaseModel):
    batch_name = models.CharField(
        max_length=100,
        help_text="Name of the batch (e.g., Batch - 2021, Batch - 2022,Batch -  2023).",
        unique=True,
    )
    batch_admitted_year = models.CharField(
        max_length=100, help_text="Year in which the batch was admitted (e.g., 2021)."
    )
    batch_lookup = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional field used for internal batch mapping or lookup codes.",
    )

    def __str__(self):
        return f"{self.batch_name}"

    class Meta:
        verbose_name = "Batch"
        verbose_name_plural = "Batches"


class BatchCurriculum(BaseModel):
    batch = models.ForeignKey(
        "batch_management.Batch",
        on_delete=models.CASCADE,
        related_name="batch_curricula",
        help_text="The batch to which this curriculum applies.",
    )
    branch = models.ForeignKey(
        "user_management.branch",
        on_delete=models.CASCADE,
        related_name="branch_curricula",
        help_text="The branch (department) to which this curriculum is assigned.",
    )
    curriculum = models.ForeignKey(
        "curriculum_management.Curriculum",
        on_delete=models.CASCADE,
        help_text="The curriculum assigned to the batch and branch.",
    )

    def __str__(self):
        return f"{self.batch.batch_name} - {self.branch.branch_name} Curriculum"

    class Meta:
        unique_together = ("batch", "branch", "curriculum")
        verbose_name = "Batch Curriculum"
        verbose_name_plural = "Batch Curricula"
        app_label = "batch_management"


auditlog.register(Batch)
auditlog.register(BatchCurriculum)
