from django.db.models import Count
from slotbook_management.models import SlotBookEntry
from profile_management.models import FacultyMaster
from django.db.models import Prefetch
from registration_management.models.registration_models import (
    StudentCourseRegistrationDetail,
)
from course_management.models import CourseSemesterMapping


class FacultyCourseRepo:
    @staticmethod
    def get_courses_by_faculty(faculty: FacultyMaster, period=None):
        """
        Fetch courses assigned to a faculty with classroom and student count.
        Optional filter by period.
        """
        try:
            filters = {"faculty": faculty}
            if period:
                filters["slot_book__period"] = period

            slotbook_entries = (
                SlotBookEntry.objects.filter(**filters)
                .select_related(
                    "course_number",
                    "slot_book",
                    "slot",
                    "faculty",
                    "classroom",
                    "cc_chair",
                )
                .prefetch_related(
                    "co_faculties",
                    Prefetch(
                        "course_registration_details",
                        queryset=StudentCourseRegistrationDetail.objects.select_related(
                            "student"
                        ),
                    ),
                    Prefetch(
                        "course_number__coursesemestermapping_set",
                        queryset=CourseSemesterMapping.objects.select_related(
                            "semester"
                        ),
                    ),
                )
                .annotate(student_count=Count("course_registration_details"))
            )

            return slotbook_entries, None
        except Exception as e:
            return None, str(e)
