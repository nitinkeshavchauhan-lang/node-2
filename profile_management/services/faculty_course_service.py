# faculty_management/services/faculty_course_service.py
from profile_management.infrastructure.faculty_course_repo import FacultyCourseRepo


class FacultyCourseService:
    @staticmethod
    def fetch_faculty_courses(faculty, period=None):
        return FacultyCourseRepo.get_courses_by_faculty(faculty, period)
