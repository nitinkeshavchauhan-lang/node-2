from profile_management.infrastructure.student_academic_detail_repo import (
    StudentFacultyAdvisorRepo,
)


class StudentFacultyAdvisorService:
    @staticmethod
    def get_student_faculty_advisor(user):
        faculty_advisor = StudentFacultyAdvisorRepo.get_faculty_advisor(user)

        if not faculty_advisor:
            return None, "No faculty advisor assigned."

        return {
            "faculty_code": faculty_advisor.faculty_code,
            "first_name": faculty_advisor.user.first_name,
            "last_name": faculty_advisor.user.last_name,
            "department": faculty_advisor.department_code.department_name
            if faculty_advisor.department_code
            else None,
            "area_of_specialization": faculty_advisor.area_of_specialization,
        }, None
