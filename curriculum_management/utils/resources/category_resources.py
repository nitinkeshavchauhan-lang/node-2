from curriculum_management.models import Category
from study_on_campus.utils.common_classes import BaseImportExportResource


class CategoryResource(BaseImportExportResource):
    class Meta:
        model = Category
