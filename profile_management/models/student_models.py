from django.contrib.auth.models import User
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from study_on_campus.utils.common_classes import BaseModel


class StudentMaster(models.Model):
    roll_no = models.OneToOneField(
        User,
        to_field="username",
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={"groups__name": "Student"},
        related_name="student_roll_no",
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    display_name = models.CharField(max_length=100, blank=True, null=True)

    gender = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "Gender"},
        related_name="gender_students",
    )
    dob = models.DateField(blank=True, null=True)
    nationality = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "Nationality"},
        related_name="nationality_students",
    )

    current_address1 = models.CharField(max_length=255, blank=True, null=True)
    current_address2 = models.CharField(max_length=255, blank=True, null=True)
    current_city = models.CharField(max_length=100, blank=True, null=True)
    current_state = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "State"},
        related_name="current_state_students",
    )
    current_zip = models.CharField(max_length=20, blank=True, null=True)
    current_country = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "Country"},
        related_name="current_country_students",
    )

    permanent_address1 = models.CharField(max_length=255, blank=True, null=True)
    permanent_address2 = models.CharField(max_length=255, blank=True, null=True)
    permanent_city = models.CharField(max_length=100, blank=True, null=True)
    permanent_state = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "State"},
        related_name="permanent_state_students",
    )
    permanent_zip = models.CharField(max_length=20, blank=True, null=True)
    permanent_country = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "Country"},
        related_name="permanent_country_students",
    )

    email_id = models.EmailField(blank=True, null=True)
    secondary_mail = models.EmailField(blank=True, null=True)

    student_mobile_number = PhoneNumberField(blank=True, null=True)
    student_alternate_mobile_number = PhoneNumberField(blank=True, null=True)
    parent_mobile_number = PhoneNumberField(blank=True, null=True)
    father_mobile_no = PhoneNumberField(blank=True, null=True)

    guardian_name = models.CharField(max_length=100, blank=True, null=True)
    annual_income = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True
    )
    exact_annual_income = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True
    )

    category = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "Caste"},
        related_name="caste_students",
    )

    doj = models.DateTimeField()

    marital_status = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "MaritalStatus"},
        related_name="marital_status_students",
    )
    date_of_marriage = models.DateField(blank=True, null=True)
    marriage_certificate_id = models.CharField(max_length=50, blank=True, null=True)

    is_physically_challenged = models.BooleanField(default=False)
    physically_challenged_remarks = models.TextField(blank=True, null=True)
    nature_of_disability = models.CharField(max_length=255, blank=True, null=True)
    physically_challenged_type = models.CharField(max_length=100, blank=True, null=True)

    scholarship_type = models.CharField(max_length=100, blank=True, null=True)
    gate_score = models.FloatField(blank=True, null=True, default=0.0)
    all_india_rank = models.IntegerField(blank=True, null=True)

    is_pc_taken = models.BooleanField(default=False)

    blood_group = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "BloodGroup"},
        related_name="blood_group_students",
    )

    alloted_category = models.CharField(max_length=50, blank=True, null=True)

    updated_by = models.CharField(max_length=100, blank=True, null=True)
    updated_on = models.DateTimeField(auto_now=True)

    religion = models.CharField(max_length=50, blank=True, null=True)
    aadhaar_no = models.CharField(max_length=12, blank=True, null=True)
    previous_institute_name = models.CharField(max_length=255, blank=True, null=True)
    iitm_staff = models.BooleanField(default=False)
    parent_email = models.EmailField(blank=True, null=True)
    student_mobile_number_verified_on = models.DateTimeField(blank=True, null=True)
    parent_mobile_number_verified_on = models.DateTimeField(blank=True, null=True)

    student_mobile_country_code = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CountryCode"},
        related_name="student_mobile_country_code_students",
    )
    parent_mobile_country_code = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CountryCode"},
        related_name="parent_mobile_country_code_students",
    )

    ssp_user_id = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        app_label = "profile_management"
        verbose_name = "Student Master"

    def __str__(self):
        string_representation = str(self.roll_no.username) + "-" + self.first_name
        return string_representation


class StudentAcademicDetail(BaseModel):
    roll_no = models.OneToOneField(
        User,
        to_field="username",
        on_delete=models.CASCADE,
        limit_choices_to={"groups__name": "Student"},
        related_name="student_roll_no_academic_details",
    )
    department = models.ForeignKey(
        "user_management.Department",
        to_field="department_code",
        on_delete=models.CASCADE,
        related_name="student_department",
        help_text="Department that the student belongs.",
    )
    branch = models.ForeignKey(
        "user_management.Branch",
        to_field="branch_code",
        related_name="student_branches",
        on_delete=models.CASCADE,
        help_text="Branch that the student belongs.",
    )
    program = models.ForeignKey(
        "user_management.Program",
        to_field="program_id",
        related_name="student_programs",
        on_delete=models.CASCADE,
        help_text="Program that the student belongs.",
    )
    bachelors_curricula = models.ForeignKey(
        "batch_management.BatchCurriculum",
        related_name="batch_curricula_bachelors",
        blank=True,
        on_delete=models.SET_NULL,
        null=True,
    )
    masters_curricula = models.ForeignKey(
        "batch_management.BatchCurriculum",
        related_name="batch_curricula_masters",
        blank=True,
        on_delete=models.SET_NULL,
        null=True,
    )
    phd_curricula = models.ForeignKey(
        "batch_management.BatchCurriculum",
        related_name="batch_curricula_phd",
        blank=True,
        on_delete=models.SET_NULL,
        null=True,
    )
    iddd_curricula = models.ForeignKey(
        "batch_management.BatchCurriculum",
        related_name="batch_curricula_iddd",
        blank=True,
        on_delete=models.SET_NULL,
        null=True,
    )
    semester = models.CharField(
        blank=True,
        null=True,
    )
    period = models.CharField(
        blank=True,
        null=True,
    )
    residency_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "ResidencyType"},
        related_name="residency_type_students",
    )
    faculty_advisor = models.ForeignKey(
        "profile_management.FacultyMaster",
        to_field="faculty_code",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="faculty_advisor_students",
    )
    student_status = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "StudentStatus"},
        related_name="status_type_students",
    )
    status_remarks = models.CharField(max_length=255, blank=True, null=True)
    status_effective_from = models.DateTimeField(auto_now=True)
    is_enrolled = models.BooleanField(default=0)
    # minority_stream_type
    is_withdrawn = models.BooleanField(default=0)
    withdrawal_reason = models.CharField(max_length=255, blank=True, null=True)
    withdrawal_from = models.DateTimeField(null=True, blank=True)
    course_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "TypeOfCourse"},
        related_name="course_type_students",
    )
    app_reg_no = models.CharField(max_length=8, blank=True, null=True)
    is_honors = models.BooleanField(default=0)
    old_roll_no = models.CharField(blank=True, null=True)
    updated_by = models.CharField(max_length=100, blank=True, null=True)
    account_no = models.CharField(max_length=25, null=True, blank=True)
    is_direct_phd = models.BooleanField(default=0)
    is_bmd_shcolar = models.BooleanField(default=0)
    is_iddd = models.BooleanField(default=0)
    iddd_program_id = models.ForeignKey(
        "user_management.Program",
        to_field="program_id",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="iddd_program_id_students",
    )
    iddd_branch_code = models.ForeignKey(
        "user_management.Branch",
        to_field="branch_code",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="iddd_branch_code_students",
    )

    def __str__(self):
        return str(self.roll_no.username)
