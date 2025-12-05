from study_on_campus.utils.common_classes import BaseModel
from django.db import models
from django.contrib.auth.models import User
from auditlog.registry import auditlog
from .registration_models import StudentCourseRegistrationDetail
from registration_management.utils.resources.constants import BatchConstants


class CourseBatchCreationRequest(BaseModel):
    slotbook_entry = models.ForeignKey(
        "slotbook_management.SlotBookEntry",
        on_delete=models.CASCADE,
        related_name="course_batch_creation_request",
    )
    number_of_batches = models.PositiveIntegerField(blank=True, null=True)
    students_per_batch = models.PositiveIntegerField(blank=True, null=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="course_batch_creation_request",
    )

    @property
    def number_of_registered_students(self):
        return StudentCourseRegistrationDetail.objects.filter(
            slotbook_entry=self.slotbook_entry
        ).count()

    def __str__(self):
        return (
            f"{self.slotbook_entry} - {self.slotbook_entry.faculty} - {self.created_by}"
        )


class CourseBatch(BaseModel):
    batch_name = models.CharField(max_length=200)
    slotbook_entry = models.ForeignKey(
        "slotbook_management.SlotBookEntry",
        on_delete=models.CASCADE,
        related_name="course_batch",
    )
    batch_creation_request = models.ForeignKey(
        "registration_management.CourseBatchCreationRequest",
        on_delete=models.CASCADE,
        related_name="course_batch",
        null=True,
        blank=True,
    )
    batch_number = models.PositiveIntegerField(default=1)
    classroom = models.ForeignKey(
        "classroom_management.Classroom",
        on_delete=models.CASCADE,
        related_name="course_batch",
        blank=True,
        null=True,
    )
    slot = models.ForeignKey(
        "slotbook_management.SlotMaster",
        on_delete=models.CASCADE,
        related_name="course_batch",
        null=True,
        blank=True,
    )
    faculty = models.ForeignKey(
        "profile_management.FacultyMaster",
        on_delete=models.CASCADE,
        related_name="course_batch",
        null=True,
        blank=True,
    )

    class Meta:
        app_label = "registration_management"
        verbose_name = "Course Batch"
        verbose_name_plural = "Course Batches"

    def __str__(self):
        batch_name = self.batch_name or BatchConstants.UNNAMED_BATCH.value
        course_number = (
            getattr(
                self.slotbook_entry.course_number,
                "course_number",
                BatchConstants.UNKNOWN_COURSE.value,
            )
            if self.slotbook_entry
            else BatchConstants.UNKNOWN_COURSE.value
        )
        slot_name = (
            getattr(self.slot, "slot_name", BatchConstants.UNKNOWN_SLOT.value)
            if self.slot
            else BatchConstants.UNKNOWN_SLOT.value
        )
        faculty_name = (
            getattr(self.faculty, "name", str(self.faculty))
            if self.faculty
            else BatchConstants.UNKNOWN_FACULTY.value
        )
        classroom_name = (
            getattr(self.classroom, "name", str(self.classroom))
            if self.classroom
            else BatchConstants.UNKNOWN_CLASSROOM.value
        )

        return f"{batch_name} - {course_number} - {slot_name} - {faculty_name} - {classroom_name}"


class CourseBatchMember(BaseModel):
    course_batch = models.ForeignKey(
        "registration_management.CourseBatch",
        on_delete=models.CASCADE,
        related_name="course_batch_members",
    )
    semester = models.ForeignKey(
        "config_management.Semester",
        on_delete=models.CASCADE,
        related_name="course_batch_members",
        null=True,
        blank=True,
    )
    student = models.ForeignKey(
        "profile_management.StudentMaster",
        on_delete=models.CASCADE,
        related_name="course_batch_members",
    )

    def __str__(self):
        student_name = getattr(
            self.student.roll_no, "username", BatchConstants.UNKNOWN_STUDENT.value
        )
        batch_name = getattr(
            self.course_batch, "batch_name", BatchConstants.UNKNOWN_BATCH.value
        )
        course_number = getattr(
            self.course_batch.slotbook_entry.course_number,
            "course_number",
            "Unknown Course",
        )
        slot_name = getattr(
            self.course_batch.slot, "slot_name", BatchConstants.UNKNOWN_SLOT.value
        )
        faculty_name = getattr(
            self.course_batch.faculty, "name", BatchConstants.UNKNOWN_FACULTY.value
        )

        return f"{student_name} in {batch_name} - {course_number} - {slot_name} - {faculty_name}"

    class Meta:
        app_label = "registration_management"
        verbose_name = "Course Batch Member"
        verbose_name_plural = "Course Batch Members"
        unique_together = ("course_batch", "student", "semester")


auditlog.register(CourseBatchCreationRequest)
auditlog.register(CourseBatch)
auditlog.register(CourseBatchMember)
