from config_management.models import Semester
from study_on_campus.utils.common_classes import BaseImportExportResource


class SemesterResource(BaseImportExportResource):
    class Meta:
        model = Semester
