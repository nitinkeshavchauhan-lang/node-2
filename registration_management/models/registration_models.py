from study_on_campus.utils.common_classes import BaseModel
from django.db import models


class StudentRegistrationMenuMaster(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    period = models.ForeignKey(
        "config_management.PeriodMaster",
        on_delete=models.CASCADE,
        related_name="registration_menu",
    )
    registration_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={"combo_name": "CourseRegistrationType"},
        related_name="registration_menu",
    )
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Student Registration Menu Master"
        verbose_name_plural = "Student Registration Menu Master"
        app_label = "registration_management"


class ProgramRegistrationConfig(BaseModel):
    menu = models.ForeignKey(
        StudentRegistrationMenuMaster,
        on_delete=models.CASCADE,
        related_name="program_registration_config",
    )
    program = models.ForeignKey(
        "user_management.Program",
        on_delete=models.CASCADE,
        related_name="program_registration_config",
    )

    is_open = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.menu.name} - {self.program.name}"

    class Meta:
        app_label = "registration_management"
        unique_together = ("menu", "program")
        verbose_name = "Program Registration Config"
        verbose_name_plural = "Program Registration Configs"


class StudentCourseRegistrationDetail(BaseModel):
    slotbook_entry = models.ForeignKey(
        "slotbook_management.SlotBookEntry",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="course_registration_details",
    )
    semester = models.ForeignKey(
        "config_management.Semester",
        on_delete=models.CASCADE,
        to_field="semester_name",
        related_name="course_registration_details",
        null=True,
        blank=True,
    )
    student = models.ForeignKey(
        "profile_management.StudentMaster",
        on_delete=models.CASCADE,
        to_field="roll_no",
        related_name="course_registration_details",
    )
    category = models.ForeignKey(
        "curriculum_management.Category",
        on_delete=models.CASCADE,
        to_field="category_code",
        related_name="course_registration_details",
        null=True,
        blank=True,
    )
    registered_date = models.DateTimeField(null=True, blank=True)
    course_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={"combo_name": "CourseType"},
        related_name="course_registration_details",
    )
    registration_type = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={"combo_name": "CourseRegistrationType"},
        related_name="registration_type",
    )

    class Meta:
        app_label = "registration_management"
        verbose_name = "Student Course Registration Detail"
        verbose_name_plural = "Student Course Registration Details"

    def __str__(self):
        student_str = str(self.student.roll_no if self.student else "Unknown Student")
        slotbook_str = str(
            self.slotbook_entry if self.slotbook_entry else "No SlotBook"
        )
        course_type_str = str(
            self.course_type.value_text if self.course_type else "Unknown CourseType"
        )
        registration_type_str = str(
            self.registration_type.value_text
            if self.registration_type
            else "Unknown RegistrationType"
        )

        return f"{student_str} | {slotbook_str} | {course_type_str} ({registration_type_str})"
