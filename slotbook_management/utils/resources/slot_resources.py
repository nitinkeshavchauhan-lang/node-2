from import_export.fields import Field
from import_export.widgets import ForeignKeyWidget, ManyToManyWidget, JSONWidget

from slotbook_management.models import SlotBook
from slotbook_management.models import SlotBookEntry
from user_management.models import Department
from config_management.models import PeriodMaster
from slotbook_management.models import SlotMaster
from slotbook_management.models import SlotTiming
from course_management.models import CourseMaster
from profile_management.models import FacultyMaster
from classroom_management.models import Classroom
from study_on_campus.utils.common_classes import BaseImportExportResource

from .widgets import (
    ClassroomWidget,
    SlotMasterWidget,
    FacultyMasterWidget,
    CourseMasterWidget,
)


class SlotMasterResource(BaseImportExportResource):
    class Meta:
        model = SlotMaster


class SlotTimingResource(BaseImportExportResource):
    slot = Field(
        column_name="slot",
        attribute="slot",
        widget=ForeignKeyWidget(SlotMaster, "slot_name"),
    )

    class Meta:
        model = SlotTiming
        import_id_fields = ("slot", "slot_day", "slot_start_time", "slot_end_time")
        fields = (
            "slot",
            "slot_day",
            "slot_start_time",
            "slot_end_time",
            "slot_duration",
        )
        report_skipped = True


class SlotBookResource(BaseImportExportResource):
    department = Field(
        column_name="department",
        attribute="department",
        widget=ForeignKeyWidget(Department, "department_code"),
    )
    period = Field(
        column_name="period",
        attribute="period",
        widget=ForeignKeyWidget(PeriodMaster, "period_name"),
    )

    class Meta:
        model = SlotBook
        import_id_fields = ("name", "department")
        fields = ("name", "department", "period")
        report_skipped = True


class SlotBookEntryResource(BaseImportExportResource):
    slot_book = Field(
        column_name="slot_book",
        attribute="slot_book",
        widget=ForeignKeyWidget(SlotBook, "name"),
    )
    slot = Field(
        column_name="slot",
        attribute="slot",
        widget=SlotMasterWidget(SlotMaster, "slot_name"),
    )
    course_number = Field(
        column_name="course_number",
        attribute="course_number",
        widget=CourseMasterWidget(CourseMaster, "course_number"),
    )
    faculty = Field(
        column_name="faculty",
        attribute="faculty",
        widget=FacultyMasterWidget(FacultyMaster, "faculty_code"),
    )
    co_faculties = Field(
        column_name="co_faculties",
        attribute="co_faculties",
        widget=ManyToManyWidget(FacultyMaster, field="faculty_code", separator=","),
    )

    cc_chair = Field(
        column_name="cc_chair",
        attribute="cc_chair",
        widget=FacultyMasterWidget(FacultyMaster, "faculty_code"),
    )
    classroom = Field(
        column_name="classroom",
        attribute="classroom",
        widget=ClassroomWidget(Classroom, "room_name"),
    )
    registration_rules = Field(
        column_name="registration_rules",
        attribute="registration_rules",
        widget=JSONWidget(),
    )
    capacity = Field(
        column_name="capacity",
        attribute="capacity",
        widget=JSONWidget(),
    )

    class Meta:
        model = SlotBookEntry
        import_id_fields = ("slot_book", "slot", "course_number", "faculty")
        fields = (
            "slot_book",
            "slot",
            "course_number",
            "cc_chair",
            "faculty",
            "co_faculties",
            "registration_rules",
            "classroom",
            "capacity",
        )
        report_skipped = True

    def skip_row(self, instance, original, row, import_validation_errors=None):
        if not getattr(instance, "faculty", None):
            return True
        if not getattr(instance, "course_number", None):
            return True
        return super().skip_row(instance, original, row, import_validation_errors)
