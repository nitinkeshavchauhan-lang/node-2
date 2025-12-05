from user_management.models import DepartmentMember
from config_management.models import PeriodMaster
from slotbook_management.models import SlotBookEntry
from django.db.models import Count, Prefetch
from registration_management.models.registration_models import (
    StudentCourseRegistrationDetail,
)
from course_management.models import CourseSemesterMapping


class DepartmentCoursesRepo:
    @staticmethod
    def get_courses_by_department_and_period(user, current_role, period=None):
        try:
            membership = DepartmentMember.objects.get(
                member=user, membership_type__membership_type=current_role
            )

            filters = {
                "slot_book__department__department_code": membership.department.department_code
            }
            if period and period != "all":
                filters["slot_book__period__id"] = period
            elif not period:
                latest_period = PeriodMaster.objects.order_by(
                    "-period_start_date"
                ).first()
                if latest_period:
                    filters["slot_book__period__id"] = latest_period.id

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
            # Add unique semesters as a list on each entry
            for entry in slotbook_entries:
                semesters = entry.course_number.coursesemestermapping_set.all()
                entry.unique_semesters = list({s.semester.semester for s in semesters})

            return slotbook_entries, None

        except Exception as e:
            return None, str(e)
