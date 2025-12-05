from registration_management.infrastructure import StudentCourseRegistrationDetailRepo


class StudentCourseRegistrationService:
    @staticmethod
    def get_registered_course_from_period(form_data: dict):
        filters = {
            "slotbook_entry__slot_book__period": form_data["period"],
            "student__roll_no": form_data["user"],
        }
        return StudentCourseRegistrationDetailRepo.filter_registerd_courses_by_fields(
            filters=filters
        )
