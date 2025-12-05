from import_export import fields
from import_export.widgets import ForeignKeyWidget, IntegerWidget, BooleanWidget
from study_on_campus.utils.common_classes import BaseImportExportResource
from grade_management.models import ProgramGradeConfig
from user_management.models import Program
from config_management.models import ComboValueMaster
from grade_management.utils.resources.widgets import CourseGradeWidget


class ProgramGradeConfigResource(BaseImportExportResource):
    program = fields.Field(
        column_name="program",
        attribute="program",
        widget=ForeignKeyWidget(Program, "program_name"),
    )

    grade_type = fields.Field(
        column_name="grade_type",
        attribute="grade_type",
    )

    grade = fields.Field(
        column_name="grade",
        attribute="grade",
        widget=CourseGradeWidget(ComboValueMaster, "key_text"),
    )

    grade_points = fields.Field(
        column_name="grade_points",
        attribute="grade_points",
        widget=IntegerWidget(),
    )

    is_pass_grade = fields.Field(
        column_name="is_pass_grade",
        attribute="is_pass_grade",
        widget=BooleanWidget(),
    )

    allow_supplementary = fields.Field(
        column_name="allow_supplementary",
        attribute="allow_supplementary",
        widget=BooleanWidget(),
    )

    allow_improvement = fields.Field(
        column_name="allow_improvement",
        attribute="allow_improvement",
        widget=BooleanWidget(),
    )

    class Meta:
        model = ProgramGradeConfig
        import_id_fields = ("program", "grade_type", "grade")
        exclude = ("id",)
        fields = (
            "program",
            "grade_type",
            "grade",
            "grade_points",
            "is_pass_grade",
            "allow_supplementary",
            "allow_improvement",
        )
