from profile_management.models import StudentMaster


class StudentRepo:
    @staticmethod
    def get_student_by_id(student_id: str):
        try:
            student = StudentMaster.objects.get(id=student_id)
            return student, None
        except Exception as e:
            return None, str(e)
