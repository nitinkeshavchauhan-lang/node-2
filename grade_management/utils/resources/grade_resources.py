from import_export import fields
from import_export.widgets import ForeignKeyWidget
from study_on_campus.utils.common_classes import BaseImportExportResource
from grade_management.models.grade_models import GradeCutoff
from grade_management.models.program_grade_config_models import ProgramGradeConfig
from grade_management.utils.resources.widgets import (
    CourseBatchWidgetFromString,
    ProgramGradeConfigWidget,
)
from user_management.models.program_models import Program
from import_export import widgets


class GradeCutoffResource(BaseImportExportResource):
    section = fields.Field(
        column_name="section",
        attribute="section",
        widget=CourseBatchWidgetFromString(),
    )

    program = fields.Field(
        column_name="program",
        attribute="program",
        widget=ForeignKeyWidget(Program, "program_name"),
    )
    grade = fields.Field(
        column_name="grade",
        attribute="grade",
        widget=ProgramGradeConfigWidget(ProgramGradeConfig, "id"),
    )

    cutoff = fields.Field(
        column_name="cutoff",
        attribute="cutoff",
        widget=widgets.FloatWidget(),
    )

    class Meta:
        model = GradeCutoff
        fields = (
            "section",
            "period",
            "faculty_code",
            "department_code",
            "program",
            "grade",
            "cutoff",
        )
        import_id_fields = ("section", "grade")
