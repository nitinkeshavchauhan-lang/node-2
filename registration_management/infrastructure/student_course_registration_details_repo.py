from registration_management.models import StudentCourseRegistrationDetail


class StudentCourseRegistrationDetailRepo:
    @staticmethod
    def filter_registerd_courses_by_fields(filters: dict):
        try:
            courses = StudentCourseRegistrationDetail.objects.filter(**filters)
            return courses, None
        except Exception as e:
            return None, str(e)
