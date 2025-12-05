from django.contrib.auth.models import User, Group
from import_export import fields
from import_export.widgets import ForeignKeyWidget
from .widgets import CaseInsensitiveUsernameWidget
from config_management.models import ComboValueMaster
from profile_management.models import (
    StudentMaster,
    StudentAcademicDetail,
    FacultyMaster,
)
from user_management.models import Department, Branch, Program
from batch_management.models import BatchCurriculum
from study_on_campus.utils.common_classes import BaseImportExportResource

from .widgets import (
    CountryCodeWidget,
    ResidenceTypeWidget,
    StudentStatusWidget,
    TypeOfCourseWidget,
    BatchCurriculumWidget,
    NullableFloatWidget,
    MultiFormatDateWidget,
    NullableForeignKeyWidget,
    FacultyMasterWidget,
    BranchWidget,
)


class StudentMasterResource(BaseImportExportResource):
    roll_no = fields.Field(
        column_name="roll_no",
        attribute="roll_no",
        widget=ForeignKeyWidget(User, "username"),
    )
    student_mobile_country_code = fields.Field(
        column_name="student_mobile_country_code",
        attribute="student_mobile_country_code",
        widget=CountryCodeWidget(ComboValueMaster, "value_text"),
    )
    gate_score = fields.Field(
        column_name="gate_score", attribute="gate_score", widget=NullableFloatWidget()
    )
    parent_mobile_country_code = fields.Field(
        column_name="parent_mobile_country_code",
        attribute="parent_mobile_country_code",
        widget=CountryCodeWidget(ComboValueMaster, "value_text"),
    )
    doj = fields.Field(
        column_name="doj",
        attribute="doj",
        widget=MultiFormatDateWidget(),
    )
    student_mobile_number_verified_on = fields.Field(
        column_name="student_mobile_number_verified_on",
        attribute="student_mobile_number_verified_on",
        widget=MultiFormatDateWidget(),
    )
    parent_mobile_number_verified_on = fields.Field(
        column_name="parent_mobile_number_verified_on",
        attribute="parent_mobile_number_verified_on",
        widget=MultiFormatDateWidget(),
    )

    def before_import_row(self, row, **kwargs):
        username = row.get("roll_no")
        first_name = str(row.get("first_name", "")).lower().title()
        if first_name:
            row["first_name"] = first_name
        if username and not User.objects.filter(username=username).exists():
            user = User.objects.create(
                username=username,
                email=row.get("email", ""),
                first_name=first_name,
            )
            group, _ = Group.objects.get_or_create(name="Student")
            user.groups.clear()
            user.groups.add(group)
            user.save()

    class Meta:
        model = StudentMaster
        import_id_fields = ("roll_no",)
        fields = (
            "roll_no",
            "first_name",
            "last_name",
            "display_name",
            "doj",
            "scholarship_type",
            "gate_score",
            "all_india_rank",
            "is_pc_taken",
            "alloted_category",
            "previous_institute_name",
            "iitm_staff",
            "physically_challenged_type",
            "student_mobile_number_verified_on",
            "parent_mobile_number_verified_on",
            "student_mobile_country_code",
            "parent_mobile_country_code",
            "ssp_user_id",
        )
        skip_unchanged = True
        report_skipped = True


class StudentAcademicDetailResource(BaseImportExportResource):
    roll_no = fields.Field(
        column_name="roll_no",
        attribute="roll_no",
        widget=CaseInsensitiveUsernameWidget(User, "username"),
    )
    department = fields.Field(
        column_name="department",
        attribute="department",
        widget=ForeignKeyWidget(Department, "department_code"),
    )
    branch = fields.Field(
        column_name="branch",
        attribute="branch",
        widget=BranchWidget(Branch, "branch_code"),
    )
    program = fields.Field(
        column_name="program",
        attribute="program",
        widget=ForeignKeyWidget(Program, "program_id"),
    )
    bachelors_curricula = fields.Field(
        column_name="bachelors_curricula",
        attribute="bachelors_curricula",
        widget=BatchCurriculumWidget(BatchCurriculum, "curriculum_name"),
    )
    masters_curricula = fields.Field(
        column_name="masters_curricula",
        attribute="masters_curricula",
        widget=ForeignKeyWidget(BatchCurriculum, "id"),
    )
    phd_curricula = fields.Field(
        column_name="phd_curricula",
        attribute="phd_curricula",
        widget=ForeignKeyWidget(BatchCurriculum, "id"),
    )
    iddd_curricula = fields.Field(
        column_name="iddd_curricula",
        attribute="iddd_curricula",
        widget=ForeignKeyWidget(BatchCurriculum, "id"),
    )
    residency_type = fields.Field(
        column_name="residency_type",
        attribute="residency_type",
        widget=ResidenceTypeWidget(ComboValueMaster, "value_text"),
    )
    faculty_advisor = fields.Field(
        column_name="faculty_advisor",
        attribute="faculty_advisor",
        widget=FacultyMasterWidget(FacultyMaster, "faculty_code"),
    )
    student_status = fields.Field(
        column_name="student_status",
        attribute="student_status",
        widget=StudentStatusWidget(ComboValueMaster, "key_text"),
    )
    status_effective_from = fields.Field(
        column_name="status_effective_from",
        attribute="status_effective_from",
        widget=MultiFormatDateWidget(),
    )

    withdrawal_from = fields.Field(
        column_name="withdrawal_from",
        attribute="withdrawal_from",
        widget=MultiFormatDateWidget(),
    )
    course_type = fields.Field(
        column_name="course_type",
        attribute="course_type",
        widget=TypeOfCourseWidget(ComboValueMaster, "value_text"),
    )
    updated_by = fields.Field(
        column_name="updated_by",
        attribute="updated_by",
    )
    iddd_program_id = fields.Field(
        column_name="iddd_program_id",
        attribute="iddd_program_id",
        widget=NullableForeignKeyWidget(Program, "program_id"),
    )
    iddd_branch_code = fields.Field(
        column_name="iddd_branch_code",
        attribute="iddd_branch_code",
        widget=NullableForeignKeyWidget(Branch, "branch_code"),
    )

    class Meta:
        model = StudentAcademicDetail
        import_id_fields = ("roll_no",)
        fields = (
            "roll_no",
            "department",
            "branch",
            "program",
            "bachelors_curricula",
            "masters_curricula",
            "phd_curricula",
            "iddd_curricula",
            "residency_type",
            "faculty_advisor",
            "student_status",
            "status_remarks",
            "semester",
            "period",
            "status_effective_from",
            "is_enrolled",
            "is_withdrawn",
            "withdrawal_reason",
            "withdrawal_from",
            "course_type",
            "app_reg_no",
            "is_honors",
            "old_rollNo",
            "updated_by",
            "account_No",
            "is_direct_phd",
            "is_bmd_shcolar",
            "is_iddd",
            "iddd_program_id",
            "iddd_branch_code",
        )
        skip_unchanged = False
        report_skipped = True

    def before_import_row(self, row, **kwargs):
        """
        Map CSV column 'curriculum' to 'bachelors_curricula' field.
        """
        roll_no = row.get("roll_no")
        if roll_no:
            roll_no_cleaned = str(roll_no).strip()
            row["roll_no"] = roll_no_cleaned

    def skip_row(self, instance, original, row, import_validation_errors=None):
        if not getattr(instance, "faculty_advisor", None):
            return True
        if not getattr(instance, "branch", None):
            return True
        return super().skip_row(instance, original, row, import_validation_errors)
