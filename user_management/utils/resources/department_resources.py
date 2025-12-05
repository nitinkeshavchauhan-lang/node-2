from import_export import fields
from import_export.widgets import ForeignKeyWidget

from study_on_campus.utils.common_classes import BaseImportExportResource
from user_management.models import Department
from user_management.models import Organization


class DepartmentResource(BaseImportExportResource):
    organization = fields.Field(
        attribute="organization",
        column_name="organization",
        widget=ForeignKeyWidget(Organization, "name"),
    )

    class Meta:
        model = Department
