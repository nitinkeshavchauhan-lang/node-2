from import_export import fields, widgets
from import_export.resources import ModelResource
from profile_management.models import StudentMaster
from curriculum_management.models import Category
from slotbook_management.models import SlotBookEntry, SlotMaster, SlotBook
from config_management.models import ComboValueMaster
from registration_management.models import StudentCourseRegistrationDetail
from registration_management.utils.resources.widgets import CourseRegistrationTypeWidget
from registration_management.utils.resources.widgets import CourseTypeWidget
from registration_management.utils.resources.widgets import MultiFormatDateWidget
from config_management.models import Semester
from .widgets import StudentMasterWidget


class StudentCourseRegistrationDetailResource(ModelResource):
    slot_book = fields.Field(column_name="slot_book")
    slot = fields.Field(column_name="slot")
    faculty = fields.Field(column_name="faculty")
    course_number = fields.Field(column_name="course_number")
    semester = fields.Field(
        column_name="semester",
        attribute="semester",
        widget=widgets.ForeignKeyWidget(Semester, "semester_name"),
    )

    student = fields.Field(
        attribute="student",
        column_name="student",
        widget=StudentMasterWidget(StudentMaster, "roll_no"),
    )

    category = fields.Field(
        attribute="category",
        column_name="category_code",
        widget=widgets.ForeignKeyWidget(Category, "category_code"),
    )

    course_type = fields.Field(
        attribute="course_type",
        column_name="course_type",
        widget=CourseTypeWidget(ComboValueMaster, "value_text"),
    )
    slot_book_entry = fields.Field(
        attribute="slotbook_entry", widget=widgets.ForeignKeyWidget(SlotBookEntry, "id")
    )
    registration_type = fields.Field(
        attribute="registration_type",
        column_name="registration_type",
        widget=CourseRegistrationTypeWidget(ComboValueMaster, "value_text"),
    )
    registered_date = fields.Field(
        attribute="registered_date",
        column_name="registered_date",
        widget=MultiFormatDateWidget(),
    )

    class Meta:
        model = StudentCourseRegistrationDetail
        import_id_fields = ("student", "slot_book_entry", "semester")
        update_existing = True
        fields = (
            "student",
            "slot_book",
            "slot_book_entry",
            "semester",
            "slot",
            "faculty",
            "course_number",
            "category",
            "course_type",
            "registration_type",
            "registered_date",
        )
        report_skipped = True

    def before_import_row(self, row, **kwargs):
        slot_book = row.get("slot_book")

        slot = row.get("slot")
        faculty = row.get("faculty")
        course_number = row.get("course_number")
        if slot:
            try:
                slot_object = SlotMaster.objects.get(slot_name=slot)
                row["slot"] = str(slot_object.id)
            except SlotMaster.DoesNotExist:
                row["slot"] = None
                slot_object = None
        if slot_book:
            slot_book_object = SlotBook.objects.filter(
                name__icontains=slot_book
            ).first()
            row["slot_book"] = str(slot_book_object.id) if slot_book_object else None

        if slot_book and slot_object and faculty and course_number:
            slot_book_entry = SlotBookEntry.objects.filter(
                slot_book=row["slot_book"],
                slot=row["slot"],
                faculty__faculty_code=faculty,
                course_number__course_number=course_number,
            ).first()
            if slot_book_entry:
                row["slot_book_entry"] = str(slot_book_entry.id)
            else:
                row["slot_book_entry"] = None
        row.pop("slot_book", None)
        row.pop("slot", None)
        row.pop("faculty", None)
        row.pop("course_number", None)
        return row

    def skip_row(self, instance, original, row, import_validation_errors=None):
        if not getattr(instance, "student", None):
            return True
        return super().skip_row(instance, original, row, import_validation_errors)
