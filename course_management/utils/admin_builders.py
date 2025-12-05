from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin

from course_management.utils.resources import CourseResource
from course_management.utils.resources import CourseSemesterMappingResource
from course_management.utils.resources import CourseTypeResource


class CourseAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("course_number", "course_name")
    resource_classes = [CourseResource]


class CourseTypeAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [CourseTypeResource]


class CourseMappingAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("course__course_number", "course__course_name")
    list_display = (
        "course",
        "semester__semester__semester_name",
        "semester__category_credit_distribution__curriculum__curriculum_name",
        "semester__category_credit_distribution__category__category_name",
    )
    resource_classes = [CourseSemesterMappingResource]
