from django.db import models
from auditlog.registry import auditlog
from .constants import MenuType
from django.urls import reverse
from django.contrib.auth.models import Group
# Create your models here.

from study_on_campus.utils.common_classes import BaseModel


class ComboValueMaster(BaseModel):
    combo_name = models.CharField(max_length=100)
    key_text = models.CharField(max_length=100)
    value_text = models.CharField(max_length=255)
    sequence_id = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        unique_together = ("combo_name", "key_text")
        verbose_name = "Combo Value Master"
        verbose_name_plural = "Combo Value Master"
        ordering = ["combo_name", "sequence_id", "value_text"]

    def __str__(self):
        return f"{self.value_text}"


class PeriodMaster(BaseModel):
    period_name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Period Name",
        help_text="Name of the period. Eg. Jan-July 2025",
    )
    period_start_date = models.DateField(
        verbose_name="Period Start Date",
        help_text="Start date of the period.",
    )
    period_end_date = models.DateField(
        verbose_name="Period End Date",
        help_text="End date of the period.",
    )

    class Meta:
        app_label = "config_management"
        verbose_name = "Period Master"
        verbose_name_plural = "Period Master"
        ordering = ["period_start_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["period_start_date", "period_end_date"],
                name="unique_period_start_date_end_date",
            ),
        ]

    def __str__(self):
        return f"{self.period_name} ({self.period_start_date} - {self.period_end_date})"


class Semester(BaseModel):
    semester_name = models.CharField(
        max_length=100, help_text="Name of the semester", unique=True
    )
    semester_number = models.CharField(
        max_length=100, help_text="Number of the Semester", null=True, blank=True
    )
    description = models.CharField(
        max_length=100, help_text="Semester Description", blank=True, null=True
    )
    semester_sequence = models.PositiveBigIntegerField(blank=True, null=True)

    def __str__(self):
        return self.semester_name

    class Meta:
        ordering = ["semester_sequence"]


class MenuMaster(BaseModel):
    name = models.CharField(max_length=200, help_text="Name of the Menu")
    parent = models.ForeignKey(
        "self", on_delete=models.CASCADE, null=True, blank=True, related_name="children"
    )
    url = models.CharField(
        max_length=200, help_text="URL of the Menu", blank=True, null=True
    )
    menu_type = models.CharField(
        max_length=100, choices=MenuType.choices(), default=MenuType.INTERNAL.value
    )
    is_enabled = models.BooleanField(default=True)
    role = models.ManyToManyField(Group, blank=True, related_name="menus")
    program = models.ManyToManyField(
        "user_management.Program", blank=True, related_name="menus"
    )
    icon = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="CSS class for the menu icon (e.g. 'fa fa-home')",
    )
    order = models.PositiveIntegerField(help_text="Ordering priority of the menu")

    def get_children(self):
        return self.children.filter(is_enabled=True).order_by("order")

    @property
    def resolved_url(self):
        if self.menu_type == MenuType.INTERNAL.value and self.url:
            try:
                return reverse(self.url)
            except Exception:
                return "#"
        return self.url or "#"

    class Meta:
        app_label = "config_management"
        ordering = ["order"]
        verbose_name = "Menu Master"
        verbose_name_plural = "Menu Master"

    def __str__(self):
        if self.parent:
            return f"{self.parent.name} → {self.name}"
        return self.name


auditlog.register(ComboValueMaster)
auditlog.register(PeriodMaster)
auditlog.register(Semester)
auditlog.register(MenuMaster)
