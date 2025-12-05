from import_export.fields import Field
from import_export.widgets import ForeignKeyWidget, ManyToManyWidget
from django.contrib.auth.models import Group
from study_on_campus.utils.common_classes import BaseImportExportResource

from config_management.models import MenuMaster
from user_management.models import Program


class MenuMasterResource(BaseImportExportResource):
    parent = Field(
        column_name="parent",
        attribute="parent",
        widget=ForeignKeyWidget(MenuMaster, "name"),
    )
    role = Field(
        column_name="role",
        attribute="role",
        widget=ManyToManyWidget(Group, field="name", separator=","),
    )
    program = Field(
        column_name="program",
        attribute="program",
        widget=ManyToManyWidget(Program, field="program_id", separator=","),
    )

    class Meta:
        model = MenuMaster
        import_id_fields = ("name",)
        fields = (
            "name",
            "parent",
            "url",
            "menu_type",
            "is_enabled",
            "role",
            "program",
            "icon",
            "order",
        )
        report_skipped = True
