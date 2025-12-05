from import_export import fields
from import_export.widgets import ForeignKeyWidget

from study_on_campus.utils.common_classes import BaseImportExportResource
from user_management.models import Branch
from user_management.models import Department
from user_management.models import Program


class TrimmedForeignKeyWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value:
            value = value.strip()
        else:
            return None
        try:
            return self.model.objects.get(**{self.field: value})
        except self.model.DoesNotExist:
            raise ValueError(f"[ERROR]'{value}' not found at row: {row}")


class BranchResource(BaseImportExportResource):
    department = fields.Field(
        attribute="department",
        column_name="department",
        widget=TrimmedForeignKeyWidget(Department, "department_code"),
    )
    program = fields.Field(
        attribute="program",
        column_name="program",
        widget=TrimmedForeignKeyWidget(Program, "program_id"),
    )

    class Meta:
        model = Branch
