from datetime import datetime

from django.utils.timezone import get_current_timezone
from django.utils.timezone import make_aware
from import_export import widgets
from import_export.widgets import Widget

from curriculum_management.models import SemesterCurriculumCategoryCreditDistribution


class MultiFormatDateWidget(Widget):
    # List all expected date formats
    DATE_FORMATS = [
        "%d-%m-%Y %H:%M",
        "%d-%m-%Y",
        "%m/%d/%Y %H:%M",
        "%m/%d/%Y",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
    ]

    def clean(self, value, row=None, *args, **kwargs):
        """
        Convert CSV date string to a timezone-aware datetime.
        Returns None if the value is empty or no formats match.
        """
        if value in (None, "", "None"):
            return None

        for fmt in self.DATE_FORMATS:
            try:
                dt = datetime.strptime(value, fmt)
                if dt.tzinfo is None:
                    dt = make_aware(dt, timezone=get_current_timezone())
                else:
                    return dt
            except (ValueError, TypeError):
                continue

        return None

    def render(self, value, obj=None):
        """Optional: convert datetime back to string for export"""
        if value is None:
            return ""
        return value.strftime("%Y-%m-%d %H:%M")


class DerivedSemesterDistributionWidget(widgets.ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        try:
            return SemesterCurriculumCategoryCreditDistribution.objects.get(
                id=row["semester"]
            )
        except SemesterCurriculumCategoryCreditDistribution.DoesNotExist:
            return None
