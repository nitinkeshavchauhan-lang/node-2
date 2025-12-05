from django.db import models
from study_on_campus.utils.common_classes import BaseModel
from grade_management.utils.constants.model_constants import GRADE_APPROVAL_CHOICES
from auditlog.registry import auditlog


class CourseGrades(BaseModel):
    student = models.ForeignKey(
        "registration_management.CourseBatchMember",
        on_delete=models.CASCADE,
        verbose_name="Student",
        related_name="course_grades_as_student",
    )
    marks = models.FloatField(verbose_name="Marks")
    grade = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CourseGrades"},
        related_name="course_grade",
    )
    attendance_grade = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={"combo_name": "Attendance"},
        related_name="course_grades_for_attendance",
    )
    remarks = models.TextField(
        max_length=500, verbose_name="Remarks", blank=True, null=True
    )
    status = models.CharField(
        max_length=50, choices=GRADE_APPROVAL_CHOICES, default="PENDING"
    )
    version = models.PositiveIntegerField(default=1)

    class Meta:
        app_label = "grade_management"
        verbose_name = "Course Grades"

    def __str__(self):
        return f"{self.student} - {self.grade or 'No Grade'} ({self.marks} Marks)"


class CourseGradesHistory(models.Model):
    course_grade = models.ForeignKey(
        "grade_management.CourseGrades",
        on_delete=models.CASCADE,
        related_name="history_records",
    )
    version = models.PositiveIntegerField()

    student = models.ForeignKey(
        "registration_management.CourseBatchMember",
        on_delete=models.CASCADE,
        related_name="course_grade_history_as_student",
    )
    previous_marks = models.FloatField()
    previous_grade = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"combo_name": "CourseGrades"},
        related_name="previous_course_grade",
    )
    previous_attendance_grade = models.ForeignKey(
        "config_management.ComboValueMaster",
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={"combo_name": "Attendance"},
        related_name="course_grade_history_attendance",
    )
    remarks = models.TextField(max_length=500, blank=True, null=True)

    class Meta:
        app_label = "grade_management"
        verbose_name = "Course Grades History"

    def __str__(self):
        return f"History v{self.version} for {self.student} - {self.previous_grade or 'No Grade'}"


auditlog.register(CourseGrades)
auditlog.register(CourseGradesHistory)
