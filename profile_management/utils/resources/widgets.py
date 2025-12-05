from datetime import datetime

from django.utils.timezone import get_current_timezone
from django.utils.timezone import make_aware
from import_export.widgets import DateTimeWidget
from import_export.widgets import FloatWidget
from import_export.widgets import ForeignKeyWidget
from import_export.widgets import IntegerWidget
from import_export.widgets import Widget

from config_management.models import ComboValueMaster


class CaseInsensitiveUsernameWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value is None:
            return None
        value = str(value).strip()
        try:
            user = self.model.objects.get(username__iexact=value)

            return user
        except self.model.DoesNotExist:
            return None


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


class FacultyMasterWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if not value:
            return None
        try:
            return self.model.objects.get(faculty_code=value)
        except self.model.DoesNotExist:
            return None


class BranchWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if not value:
            return None
        try:
            return self.model.objects.get(branch_code=value)
        except self.model.DoesNotExist:
            return None


class ResidenceTypeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="ResidenceType", value_text=value
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Residence type '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class StudentStatusWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="StudentStatus", key_text=value
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Student status '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class TypeOfCourseWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="TypeOfCourse", value_text=value
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Type of course '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e


class BatchCurriculumWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if not value:
            return None
        try:
            batch_curriculum = self.model.objects.get(curriculum__curriculum_name=value)
            return batch_curriculum
        except self.model.DoesNotExist:
            return None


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


class NullableForeignKeyWidget(ForeignKeyWidget):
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
        super().clean(value, row=None, *args, **kwargs)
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

    def render(self, value, obj=None, **kwargs):
        """Optional: convert datetime back to string for export"""
        if value is None:
            return ""
        return value.strftime("%Y-%m-%d %H:%M")
