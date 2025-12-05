from profile_management.models import StudentAcademicDetail


class StudentAcademicDetailRepo:
    @staticmethod
    def get_all_student_curricula(user):
        try:
            student_academic_details = StudentAcademicDetail.objects.filter(
                roll_no=user
            ).first()

            if not student_academic_details:
                return None, f"No academic details found for {user}"

            curricula = [
                c
                for c in [
                    student_academic_details.bachelors_curricula,
                    student_academic_details.masters_curricula,
                    student_academic_details.phd_curricula,
                    student_academic_details.iddd_curricula,
                ]
                if c
            ]

            return curricula, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_student_academic_detail_by_roll_number(student_roll_number: str):
        try:
            student_academic_detail = StudentAcademicDetail.objects.get(
                roll_no__username=student_roll_number
            )
            return student_academic_detail, None
        except Exception as e:
            return None, str(e)


class StudentFacultyAdvisorRepo:
    @staticmethod
    def get_faculty_advisor(user):
        """
        Fetch the faculty advisor for a student based on their roll_no (user).
        """
        try:
            student_detail = StudentAcademicDetail.objects.select_related(
                "faculty_advisor"
            ).get(roll_no=user)
            return student_detail.faculty_advisor
        except StudentAcademicDetail.DoesNotExist:
            return None
