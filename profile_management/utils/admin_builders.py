from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin


from profile_management.utils.resources import FacultyMasterResource
from profile_management.utils.resources import StudentMasterResource
from profile_management.utils.resources.student_master_resources import (
    StudentAcademicDetailResource,
)


class FacultyMasterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [FacultyMasterResource]
    search_fields = ("faculty_code",)


class StudentMasterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("roll_no__username",)
    resource_classes = [StudentMasterResource]


class StudentAcademicDetailAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [StudentAcademicDetailResource]
    search_fields = [
        "roll_no__username",
    ]
