from import_export import fields
from import_export.widgets import ForeignKeyWidget

from course_management.models import CourseMaster
from course_management.models import CourseSemesterMapping
from curriculum_management.models import SemesterCurriculumCategoryCreditDistribution
from study_on_campus.utils.common_classes import BaseImportExportResource

from .widgets import DerivedSemesterDistributionWidget


class CourseSemesterMappingResource(BaseImportExportResource):
    curriculum = fields.Field(
        column_name="curriculum",
    )
    semester_name = fields.Field(
        column_name="semester",
    )
    category_code = fields.Field(
        column_name="category_code",
    )
    course = fields.Field(
        attribute="course",
        column_name="course",
        widget=ForeignKeyWidget(CourseMaster, "course_number"),
    )
    semester = fields.Field(
        attribute="semester",
        column_name="semester",
        widget=DerivedSemesterDistributionWidget(
            SemesterCurriculumCategoryCreditDistribution, "id"
        ),
    )

    class Meta:
        model = CourseSemesterMapping
        import_id_fields = ()
        fields = (
            "semester",
            "curriculum",
            "category_code",
            "course",
        )

    def before_import_row(self, row, **kwargs):
        curriculum_name = row.get("curriculum")
        semester = row.get("semester_name")
        category_code = row.get("category_code")
        if curriculum_name and category_code and semester:
            try:
                semester = SemesterCurriculumCategoryCreditDistribution.objects.get(
                    semester__semester_name=semester,
                    category_credit_distribution__category__category_code=category_code,
                    category_credit_distribution__curriculum__curriculum_name=curriculum_name,
                )
                row["semester"] = semester.id
            except SemesterCurriculumCategoryCreditDistribution.DoesNotExist:
                row["semester"] = None
            row.pop("curriculum", None)
            row.pop("category_code", None)
            row.pop("semester_name", None)
