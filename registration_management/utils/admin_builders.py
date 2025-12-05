from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin

from registration_management.utils.resources.resource import (
    StudentCourseRegistrationDetailResource,
)


class StudentCourseRegistrationDetailAdmin(
    ImportExportModelAdmin, ImportExportActionModelAdmin
):
    list_display = (
        "student__roll_no",
        "slotbook_entry",
        "semester",
        "course_type",
        "registration_type",
        "registered_date",
    )
    search_fields = ("slotbook_entry__slot_book__name", "student__roll_no__username")
    resource_classes = [StudentCourseRegistrationDetailResource]


class CourseBatchCreationRequestAdmin(
    ImportExportActionModelAdmin, ImportExportModelAdmin
):
    search_fields = (
        "slotbook_entry__faculty__faculty_code",
        "slotbook_entry__course_number__course_number",
    )
