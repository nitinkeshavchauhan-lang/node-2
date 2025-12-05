from import_export.widgets import ForeignKeyWidget
from config_management.models import ComboValueMaster

from django.utils.timezone import get_current_timezone
from django.utils.timezone import make_aware
from import_export.widgets import DateTimeWidget
from import_export.widgets import Widget
from datetime import datetime
from django.db.models import Q


class CourseRegistrationTypeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="CourseRegistrationType", value_text=value
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Course Registration Type '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class CourseTypeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                Q(combo_name="CourseType", value_text__iexact=value)
                | Q(combo_name="CourseType", key_text__iexact=value),
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Course Type '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class NullableDateTimeField(DateTimeWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL"):
            return None
        return super().clean(value)


class StudentMasterWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return self.model.objects.get(roll_no__username__iexact=value)
        except self.model.DoesNotExist:
            error = f"Student '{value}' not found in StudentMaster."
            print(error)
            return None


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
                return dt
            except (ValueError, TypeError):
                continue

        return None

    def render(self, value, obj=None):
        """Optional: convert datetime back to string for export"""
        if value is None:
            return ""
        return value.strftime("%Y-%m-%d %H:%M")
