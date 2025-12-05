from auditlog.registry import auditlog
from django.db import models

from study_on_campus.utils.common_classes import BaseModel

from .credit_info_models import CurriculumCategoryCreditDistribution


class Curriculum(BaseModel):
    curriculum_name = models.CharField(
        max_length=500, help_text="Name of the curriculum (e.g., B.Tech CSE 2021)"
    )
    total_credit_requirements = models.PositiveBigIntegerField(
        help_text="Total Credit Requirement of this curriculum"
    )
    remark = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.curriculum_name

    @property
    def unallocated_credits(self):
        allocated_credits = CurriculumCategoryCreditDistribution.objects.filter(
            curriculum=self
        ).aggregate(models.Sum("minimum_credits_required"))[
            "minimum_credits_required__sum"
        ]
        unallocated_credits = self.total_credit_requirements - allocated_credits
        return unallocated_credits


auditlog.register(Curriculum)
