from django.db import models


class BaseManager(models.Manager):
    """
    A custom manager that filters out soft-deleted records by default.
    """

    def get_queryset(self):
        """
        Override get_queryset to filter out soft-deleted records.
        """
        return super().get_queryset().filter(status=1)
