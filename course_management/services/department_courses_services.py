from course_management.infrastructure.department_courses_repo import (
    DepartmentCoursesRepo,
)


class DepartmentCoursesService:
    @staticmethod
    def get_department_courses(user, role, period):
        courses, error = DepartmentCoursesRepo.get_courses_by_department_and_period(
            user, role, period
        )
        return courses, error
