from profile_management.models import FacultyMaster
from profile_management.models.student_models import StudentAcademicDetail
from django.db.models import Q


class FacultyRepo:
    @staticmethod
    def get_my_advisees(user, sort=None, search=None):
        try:
            faculty = FacultyMaster.objects.get(user=user)
            advisees = StudentAcademicDetail.objects.filter(
                faculty_advisor=faculty
            ).select_related("roll_no", "program")

            # Apply search
            if search:
                advisees = advisees.filter(
                    Q(roll_no__username__icontains=search)
                    | Q(roll_no__first_name__icontains=search)
                    | Q(roll_no__last_name__icontains=search)
                )

            # Apply sorting
            if sort == "roll_no_asc":
                advisees = advisees.order_by("roll_no__username")
            elif sort == "roll_no_desc":
                advisees = advisees.order_by("-roll_no__username")
            elif sort == "name_asc":
                advisees = advisees.order_by(
                    "roll_no__first_name", "roll_no__last_name"
                )
            elif sort == "name_desc":
                advisees = advisees.order_by(
                    "-roll_no__first_name", "-roll_no__last_name"
                )

            return advisees, None
        except FacultyMaster.DoesNotExist:
            return None, "Faculty record not found"
        except Exception as e:
            return None, str(e)
