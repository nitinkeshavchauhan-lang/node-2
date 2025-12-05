from django.db import models
from study_on_campus.utils.common_classes import BaseModel
from auditlog.registry import auditlog


class SemesterGradeCard(BaseModel):
    """
    Represents semester-wise grade card for a student.

    Database Columns Stored:
    - RollNo: Student reference
    - Semester: Semester code (01, 02, 1S, 03, 2S, 4P, 5P, 07, etc.)
    - GPA: Semester Grade Point Average or NULL if no grades
    - CGPA: Cumulative Grade Point Average up to this semester
    - EarnedCredit: Total credits earned in this semester
    - SemesterOrder: Sequence number for chronological ordering (1, 2, 3, ...)
    - UpdatedOn: Timestamp of last update (from BaseModel)

    Dynamic Calculations at Search/View Time:
    - OverallCGPA: Running cumulative GPA (calculated, not stored)
    - SCGPA: Selective CGPA (calculated based on program type)

    CGPA Calculation Rules (from requirements document):
    - CGPA: Sum(GradePoint * Credit) / Sum(Credits) for ALL grades
    - SCGPA: Same formula but filter grades based on program type:
      * For non-MS/PhD: Include S, A, B, C, D, E (exclude U, null, etc.)
      * For MS/PhD: Include only S, A, B, C (most restrictive)
    - Earned Credits: Sum of credits from successfully completed courses
    - Formula: GradePoint * Credit / Sum of Credits
    """

    student = models.ForeignKey(
        "profile_management.StudentMaster",
        on_delete=models.CASCADE,
        to_field="roll_no",
        related_name="semester_grade_cards",
        verbose_name="RollNo",
        help_text="The student for whom this semester grade card is generated.",
    )

    department = models.ForeignKey(
        "user_management.Department",
        on_delete=models.CASCADE,
        to_field="department_code",
        related_name="semester_grade_cards",
        verbose_name="Department",
        help_text="Department of the student.",
    )

    program = models.ForeignKey(
        "user_management.Program",
        on_delete=models.CASCADE,
        to_field="program_id",
        related_name="semester_grade_cards",
        verbose_name="Program",
        help_text="Program of the student.",
    )

    semester = models.CharField(
        max_length=50,
        verbose_name="Semester",
        help_text="Semester code/name (01, 02, 1S, 03, 2S, 4P, 5P, 07, etc.).",
    )

    overall_gpa = models.FloatField(
        null=True,
        blank=True,
        default=None,
        verbose_name="Overall GPA",
        db_column="overall_gpa",
        help_text="Semester Grade Point Average (Sum of GradePoint*Credit / Sum of Credits). NULL if no grades in semester.",
    )

    cgpa = models.FloatField(
        null=True,
        blank=True,
        verbose_name="CGPA",
        help_text="Cumulative Grade Point Average up to this semester (considering all grades from all semesters up to current).",
    )

    earned_credits = models.PositiveIntegerField(
        default=0,
        verbose_name="EarnedCredit",
        help_text="Total credits earned in this semester (from successfully completed courses).",
    )

    semester_order = models.PositiveIntegerField(
        default=0,
        verbose_name="SemesterOrder",
        help_text="Sequence order of semester for this student (1, 2, 3, ...).",
    )

    class Meta:
        app_label = "grade_management"
        verbose_name = "Semester Grade Card"
        verbose_name_plural = "Semester Grade Cards"
        unique_together = ("student", "semester", "program")
        ordering = ["semester_order"]
        indexes = [
            models.Index(fields=["student", "semester_order"]),
            models.Index(fields=["student", "program"]),
        ]

    def __str__(self):
        gpa_display = (
            f"{self.overall_gpa:.2f}" if self.overall_gpa is not None else "NULL"
        )
        return f"{self.student.roll_no.username} - {self.semester} (GPA: {gpa_display})"

    @property
    def total_credits(self):
        """Calculate total credits for this student across all semesters."""
        return (
            SemesterGradeCard.objects.filter(
                student=self.student, program=self.program
            ).aggregate(total=models.Sum("earned_credits"))["total"]
            or 0
        )


auditlog.register(SemesterGradeCard)
