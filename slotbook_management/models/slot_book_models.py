from django.db import models

from study_on_campus.utils.common_classes import BaseModel


class SlotBook(BaseModel):
    name = models.CharField(
        max_length=100,
        verbose_name="Name",
        help_text="Name of the slot book.",
    )
    department = models.ForeignKey(
        "user_management.Department",
        on_delete=models.CASCADE,
        verbose_name="Department",
        help_text="Department of the slot book.",
        related_name="slot_books",
    )
    period = models.ForeignKey(
        "config_management.PeriodMaster",
        on_delete=models.CASCADE,
        verbose_name="Period",
        help_text="Period of the slot book.",
        related_name="slot_books",
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.name} - {self.department.department_name}"

    class Meta:
        app_label = "slotbook_management"
        verbose_name = "Slot Book"
        unique_together = ("name", "department")


class SlotBookEntry(BaseModel):
    slot_book = models.ForeignKey(
        "slotbook_management.SlotBook",
        on_delete=models.CASCADE,
        verbose_name="Slot Book",
        help_text="Slot book of the entry.",
        related_name="slot_book_entries",
    )
    slot = models.ForeignKey(
        "slotbook_management.SlotMaster",
        on_delete=models.CASCADE,
        verbose_name="Slot",
        help_text="Slot of the entry.",
        related_name="slot_book_entries",
    )
    course_number = models.ForeignKey(
        "course_management.CourseMaster",
        on_delete=models.CASCADE,
        to_field="course_number",
        verbose_name="Course Number",
        help_text="Course number of the entry.",
        related_name="slot_book_entries",
    )
    faculty = models.ForeignKey(
        "profile_management.FacultyMaster",
        on_delete=models.CASCADE,
        to_field="faculty_code",
        verbose_name="Faculty",
        help_text="Faculty of the entry.",
        related_name="slot_book_entries",
    )
    co_faculties = models.ManyToManyField(
        "profile_management.FacultyMaster",
        blank=True,
        verbose_name="Co-Faculties",
        help_text="Co-faculties of the entry.",
        related_name="co_faculties_slot_book_entries",
    )
    cc_chair = models.ForeignKey(
        "profile_management.FacultyMaster",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        to_field="faculty_code",
        verbose_name="CC Chair",
        help_text="CC chair of the entry.",
        related_name="cc_chair_slot_book_entries",
    )
    registration_rules = models.JSONField(
        help_text="Registration rules of the entry.",
        verbose_name="Registration Rules",
        default=list,
        blank=True,
        null=True,
    )
    classroom = models.ForeignKey(
        "classroom_management.Classroom",
        on_delete=models.CASCADE,
        verbose_name="Classroom",
        help_text="Classroom of the entry.",
        blank=True,
        null=True,
        related_name="slot_book_entries",
    )
    capacity = models.JSONField(
        verbose_name="Capacity",
        help_text="Capacity of the entry.",
        default=dict,
    )

    def __str__(self):
        return f"{self.slot_book.name} - {self.course_number.course_number} - {self.slot.slot_name} -  -{self.created_at}"

    class Meta:
        app_label = "slotbook_management"
        verbose_name = "Slot Book Entry"
