from import_export import fields
from import_export.widgets import ForeignKeyWidget

from curriculum_management.models import Category
from curriculum_management.models import Curriculum
from curriculum_management.models import CurriculumCategoryCreditDistribution
from config_management.models import Semester
from curriculum_management.models import SemesterCurriculumCategoryCreditDistribution
from study_on_campus.utils.common_classes import BaseImportExportResource

from .widgets import DerivedCCDWidget


class CurriculumCategoryCreditDistributionResource(BaseImportExportResource):
    category = fields.Field(
        attribute="category",
        column_name="category",
        widget=ForeignKeyWidget(Category, "category_name"),
    )
    curriculum = fields.Field(
        attribute="curriculum",
        column_name="curriculum",
        widget=ForeignKeyWidget(Curriculum, "curriculum_name"),
    )

    class Meta:
        model = CurriculumCategoryCreditDistribution


class SemesterCurriculumCategoryCreditDistributionResource(BaseImportExportResource):
    curriculum = fields.Field(column_name="curriculum")
    category_code = fields.Field(column_name="category_code")
    semester = fields.Field(
        attribute="semester",
        column_name="semester",
        widget=ForeignKeyWidget(Semester, "semester_name"),
    )
    category_credit_distribution = fields.Field(
        attribute="category_credit_distribution",
        widget=DerivedCCDWidget(CurriculumCategoryCreditDistribution, "id"),
    )

    class Meta:
        model = SemesterCurriculumCategoryCreditDistribution
        import_id_fields = ()
        fields = [
            "semester",
            "category_code",
            "curriculum",
            "category_credit_distribution",
            "minimum_credits_required",
            "maximum_credits_allowed",
            "recommendation",
        ]

    def before_import_row(self, row, **kwargs):
        curriculum_name = row.get("curriculum")
        category_code = row.get("category_code")
        if curriculum_name and category_code:
            try:
                ccd = CurriculumCategoryCreditDistribution.objects.get(
                    curriculum__curriculum_name=curriculum_name,
                    category__category_code=category_code,
                )
                row["category_credit_distribution"] = ccd.id
            except CurriculumCategoryCreditDistribution.DoesNotExist:
                row["category_credit_distribution"] = None

        row.pop("curriculum", None)
        row.pop("category_code", None)
