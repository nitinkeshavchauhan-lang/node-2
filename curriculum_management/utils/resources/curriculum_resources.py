from curriculum_management.models import Curriculum
from study_on_campus.utils.common_classes import BaseImportExportResource


class CurriculumResource(BaseImportExportResource):
    class Meta:
        model = Curriculum
