from import_export import fields, widgets
from study_on_campus.utils.common_classes import BaseImportExportResource

from grade_management.models import CourseGrades, GradeCutoff, ProgramGradeConfig
from registration_management.models import CourseBatchMember
from config_management.models import ComboValueMaster
from profile_management.models.student_models import StudentAcademicDetail
from grade_management.utils.resources.widgets import (
    AttendanceGradeWidget,
    CourseGradeWidget,
    CourseBatchWidgetFromString,
)
from grade_management.utils.resources.widgets import CourseBatchMemberWidget
import logging
from django.core.exceptions import ValidationError

logger = logging.getLogger(__name__)


class CourseGradesResource(BaseImportExportResource):
    section = fields.Field(
        column_name="section",
        attribute="student",
        widget=CourseBatchMemberWidget(CourseBatchMember, "student__roll_no"),
    )

    grade = fields.Field(
        column_name="grade",
        attribute="grade",
        widget=CourseGradeWidget(ComboValueMaster, "key_text"),
    )

    attendance_grade = fields.Field(
        column_name="attendance_grade",
        attribute="attendance_grade",
        widget=AttendanceGradeWidget(ComboValueMaster, "key_text"),
    )

    marks = fields.Field(
        column_name="marks",
        attribute="marks",
        widget=widgets.FloatWidget(),
    )

    class Meta:
        model = CourseGrades
        fields = (
            "section",
            "attendance_grade",
            "marks",
            "grade",
            "remarks",
        )
        import_id_fields = ("section",)

    def before_import_row(self, row, **kwargs):
        """Auto assign grade using GradeCutoff slab, considering section + program"""
        try:
            marks = float(row.get("marks") or 0)
            section_value = row.get("section")
            roll_no = (row.get("student") or "").strip()
            semester_name = (row.get("semester") or "").strip()
            if not semester_name:
                raise ValidationError(f"Semester is required for roll_no={roll_no}")

            batch = CourseBatchWidgetFromString().clean(section_value, row=row)
            if not batch:
                logger.warning(
                    f"Skipping row: Could not resolve CourseBatch '{section_value}'."
                )
                return

            try:
                academic_detail = StudentAcademicDetail.objects.select_related(
                    "program"
                ).get(roll_no__exact=roll_no)
                program = academic_detail.program
            except StudentAcademicDetail.DoesNotExist:
                raise ValidationError(
                    f"No StudentAcademicDetail found for roll_no={roll_no}"
                )

            cutoffs = (
                GradeCutoff.objects.filter(section=batch, grade__program=program)
                .select_related("grade__grade")
                .order_by("-cutoff")
            )

            if not cutoffs.exists():
                raise ValidationError(
                    f"No GradeCutoff found for section={batch} and program={program}."
                )

            assigned_grade = None
            for cutoff in cutoffs:
                if marks >= cutoff.cutoff:
                    assigned_grade = cutoff.grade.grade
                    break

            if assigned_grade:
                row["grade"] = assigned_grade.key_text
                logger.info(
                    f"Assigned Grade={assigned_grade.key_text} for roll_no={roll_no}, marks={marks}"
                )
            else:
                fail_grade_config = (
                    ProgramGradeConfig.objects.filter(
                        program=program, is_pass_grade=False
                    )
                    .select_related("grade")
                    .first()
                )
                if fail_grade_config and fail_grade_config.grade:
                    row["grade"] = fail_grade_config.grade.key_text
                    logger.info(
                        f"Assigned FAIL Grade={fail_grade_config.grade.key_text} for roll_no={roll_no}, marks={marks}"
                    )
                else:
                    row["grade"] = None
                    raise ValidationError(
                        f"No cutoff matched and no fail-grade found for program={program}"
                    )

        except ValidationError:
            raise

        except Exception as e:
            logger.error(
                f"Unexpected error in grade assignment for row: {row} | Error: {e}"
            )
            raise
