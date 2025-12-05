from import_export.widgets import ForeignKeyWidget
from config_management.models import ComboValueMaster
from registration_management.models import CourseBatch, CourseBatchMember
from config_management.models import PeriodMaster
from user_management.models.program_models import Program
from grade_management.models.program_grade_config_models import ProgramGradeConfig
from profile_management.models.faculty_models import FacultyMaster
from django.core.exceptions import ValidationError
from import_export.widgets import Widget
from config_management.models import Semester
from profile_management.models import StudentMaster


class AttendanceGradeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="Attendance",
                key_text=value.strip(),
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Attendance grade '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e
        except ComboValueMaster.MultipleObjectsReturned as e:
            error = f"Multiple Attendance grades found for '{value}' — please ensure unique value_text."
            raise ValueError(error) from e


class CourseGradeWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None", "NULL", "Null"):
            return None
        try:
            return ComboValueMaster.objects.get(
                combo_name="CourseGrades",
                key_text=value.strip(),
            )
        except ComboValueMaster.DoesNotExist as e:
            error = f"Course grade '{value}' not found in ComboValueMaster."
            raise ValueError(error) from e
        except ComboValueMaster.MultipleObjectsReturned as e:
            error = f"Multiple Course grades found for '{value}' — please ensure unique key_text."
            raise ValueError(error) from e


class CourseBatchWidgetFromString(Widget):
    def clean(self, value, row=None, *args, **kwargs):
        if not value:
            raise ValueError("Section is required.")

        batch_value = value.strip()

        period_name = (row.get("period") or "").strip()
        if not period_name:
            raise ValueError(
                f"Period field is required when importing section '{value}'."
            )

        faculty_code = (row.get("faculty_code") or "").strip()
        if not faculty_code:
            raise ValueError(f"Faculty code is required for section '{value}'.")

        department_code = (row.get("department_code") or "").strip()
        if not department_code:
            raise ValueError(f"Department code is required for section '{value}'.")

        try:
            period = PeriodMaster.objects.get(period_name=period_name)
        except PeriodMaster.DoesNotExist:
            raise ValueError(
                f"Period '{period_name}' does not exist in PeriodMaster.name"
            )

        try:
            faculty = FacultyMaster.objects.get(faculty_code=faculty_code)
        except FacultyMaster.DoesNotExist:
            raise ValueError(
                f"Faculty '{faculty_code}' does not exist in FacultyMaster.name."
            )

        qs = CourseBatch.objects.filter(
            batch_name=batch_value,
            slotbook_entry__slot_book__period=period,
            faculty=faculty,
            slotbook_entry__slot_book__department__department_code=department_code,
        ).distinct()

        count = qs.count()

        if count == 1:
            return qs.first()

        if count == 0:
            raise ValueError(
                f"No CourseBatch found for section '{value}' in period '{period_name}' with department '{department_code}'."
            )

        raise ValueError(f"Multiple CourseBatch found for '{value}'. Contact admin.")


class ProgramGradeConfigWidget(ForeignKeyWidget):
    """
    Custom widget to find ProgramGradeConfig by program and grade.
    """

    def clean(self, value, row=None, *args, **kwargs):
        if not row:
            raise ValidationError("Row data is missing.")

        program_name = row.get("program")
        grade_name = row.get("grade")

        if not program_name or not grade_name:
            raise ValidationError(f"Missing Program or Grade in row: {row}")

        try:
            program = Program.objects.get(program_name__iexact=program_name.strip())
        except Program.DoesNotExist:
            raise ValidationError(f"Program '{program_name}' not found.")

        try:
            grade = ComboValueMaster.objects.get(
                combo_name="CourseGrades", key_text__iexact=grade_name.strip()
            )
        except ComboValueMaster.DoesNotExist:
            raise ValidationError(
                f"Grade '{grade_name}' not found in ComboValueMaster."
            )

        try:
            program_grade_config = ProgramGradeConfig.objects.get(
                program=program, grade=grade
            )

        except ProgramGradeConfig.DoesNotExist:
            raise ValidationError(
                f"No ProgramGradeConfig found for Program='{program_name}' and Grade='{grade_name}'."
            )

        if not program_grade_config.is_pass_grade:
            raise ValidationError(
                f"Grade '{grade_name}' is not a pass grade for Program '{program_name}'."
            )
        try:
            section_value = row.get("section")
            period_name = row.get("period")

            period = PeriodMaster.objects.get(period_name=period_name.strip())

            course_batch = (
                CourseBatch.objects.filter(
                    batch_name=section_value.strip(),
                    slotbook_entry__slot_book__period=period,
                )
                .select_related("slotbook_entry__course_number")
                .first()
            )

            if not course_batch:
                raise ValidationError(
                    f"No CourseBatch found for section '{section_value}' in period '{period_name}'."
                )

            course_master = course_batch.slotbook_entry.course_number

            is_pass_fail = getattr(course_master, "is_pass_fail_course", False)

            if (
                is_pass_fail
                and program_grade_config.grade_type.strip().upper() != "PASS_FAIL"
            ):
                raise ValueError(
                    f"Course '{course_master.course_name}' is a Pass/Fail course, "
                    f"but grade '{grade_name}' belongs to a '{program_grade_config.grade_type}' type."
                )

            elif (
                not is_pass_fail
                and program_grade_config.grade_type.strip().upper() != "GRADED"
            ):
                raise ValueError(
                    f"Course '{course_master.course_name}' is a Graded course, "
                    f"but grade '{grade_name}' belongs to a '{program_grade_config.grade_type}' type."
                )

        except Exception as e:
            raise ValidationError(f"Course grade type validation failed: {e}")

        return program_grade_config


class CourseBatchMemberWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        roll_no = (row.get("student") or "").strip()
        section = row.get("section")
        semester_name = (row.get("semester") or "").strip()

        if not roll_no:
            raise ValueError("Student roll_no is required")
        if not section:
            raise ValueError("Section/Batch is required")
        if not semester_name:
            raise ValueError(f"Semester is required for roll_no={roll_no}")

        try:
            student = StudentMaster.objects.get(roll_no=roll_no)
        except StudentMaster.DoesNotExist:
            raise ValueError(f"Student with roll_no={roll_no} does not exist")

        batch = CourseBatchWidgetFromString().clean(section, row=row)

        try:
            semester = Semester.objects.get(semester_name=semester_name)
        except Semester.DoesNotExist:
            raise ValueError(
                f"Semester '{semester_name}' does not exist for roll_no={roll_no}"
            )

        try:
            return CourseBatchMember.objects.get(
                student=student,
                course_batch=batch,
                semester=semester,
            )
        except CourseBatchMember.DoesNotExist:
            raise ValueError(
                f"No CourseBatchMember found for roll_no={roll_no}, "
                f"batch={batch.batch_name}, semester={semester_name}"
            )
        except CourseBatchMember.MultipleObjectsReturned:
            raise ValueError(
                f"Multiple CourseBatchMember found for roll_no={roll_no}, "
                f"batch={batch.batch_name}, semester={semester_name}"
            )
