from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin

from curriculum_management.utils.resources import CategoryResource
from curriculum_management.utils.resources import (
    CurriculumCategoryCreditDistributionResource,
)
from curriculum_management.utils.resources import CurriculumResource
from curriculum_management.utils.resources import (
    SemesterCurriculumCategoryCreditDistributionResource,
)


class CategoryAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [CategoryResource]


class CurriculumAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [CurriculumResource]


class CurriculumCategoryCreditDistributionAdmin(
    ImportExportModelAdmin, ImportExportActionModelAdmin
):
    resource_classes = [CurriculumCategoryCreditDistributionResource]
    search_fields = ["curriculum__curriculum_name"]


class SemesterCurriculumCategoryCreditDistributionAdmin(
    ImportExportModelAdmin, ImportExportActionModelAdmin
):
    resource_classes = [SemesterCurriculumCategoryCreditDistributionResource]
    search_fields = [
        "semester__semester_name",
        "category_credit_distribution__category__category_name",
    ]
