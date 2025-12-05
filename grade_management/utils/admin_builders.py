from import_export.admin import ImportExportActionModelAdmin, ImportExportModelAdmin
from grade_management.utils.resources.grade_resources import (
    GradeCutoffResource,
)
from grade_management.utils.resources.course_grade_resources import CourseGradesResource
from grade_management.utils.resources.program_grade_config_resources import (
    ProgramGradeConfigResource,
)


class GradeCutoffAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [GradeCutoffResource]
    list_display = ("section", "grade", "cutoff")


class CourseGradeAdmin(ImportExportActionModelAdmin, ImportExportModelAdmin):
    resource_classes = [CourseGradesResource]


class ProgramGradeConfigAdmin(ImportExportActionModelAdmin, ImportExportModelAdmin):
    resource_classes = [ProgramGradeConfigResource]
