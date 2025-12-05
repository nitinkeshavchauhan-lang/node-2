from auditlog.registry import auditlog
from django.core.validators import RegexValidator
from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class CategoryManager(models.Manager):
    """Custom manager to return only external course types, ordered by 'order' field."""

    def get_queryset(self):
        return super().get_queryset().filter(is_internal=False).order_by("order")


class Category(BaseModel):
    category_name = models.CharField(max_length=100, help_text="Name of the category")
    category_description = models.CharField(
        max_length=100, help_text="Description of the Category"
    )
    category_code = models.CharField(
        max_length=3,
        help_text="Short code for the category (e.g., H,S,P)",
        unique=True,
        validators=[
            RegexValidator(
                regex=r"^[A-Za-z]{1,3}$",
                message="Category code must contain only 1 to 3 letters.",
                code="invalid_category_code",
            )
        ],
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Order",
        help_text="Order of this category.",
    )
    is_internal = models.BooleanField(
        default=False,
        help_text="Indicates whether this category is internal or external.",
    )
    objects = models.Manager()
    externals = CategoryManager()

    class Meta:
        app_label = "curriculum_management"
        unique_together = ("category_name", "category_code")
        ordering = ["order"]

    def __str__(self):
        string_representation = self.category_name + " - " + self.category_code
        return string_representation


auditlog.register(Category)
