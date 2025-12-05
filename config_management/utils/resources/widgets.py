from datetime import datetime

from django.utils.timezone import get_current_timezone
from django.utils.timezone import make_aware
from import_export.widgets import DateTimeWidget
from import_export.widgets import FloatWidget
from import_export.widgets import ForeignKeyWidget
from import_export.widgets import IntegerWidget
from import_export.widgets import Widget

from config_management.models import ComboValueMaster


class CountryCodeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="CountryCode", value_text=value
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Country code '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class NullableFloatWidget(FloatWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL"):
            return None
        return super().clean(value)


class NullableIntegerWidget(IntegerWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None"):
            return None
        return super().clean(value)


class NullableDateTimeField(DateTimeWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL"):
            return None
        return super().clean(value)


class MultiFormatDateWidget(Widget):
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
