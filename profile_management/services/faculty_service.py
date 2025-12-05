from profile_management.infrastructure import FacultyRepo
from django.core.paginator import Paginator

# class FacultyService:
#     @staticmethod
#     def fetch_my_advisees(user):
#         advisees, error = FacultyRepo.get_my_advisees(user)
#         if error:
#             return None, error
#         return advisees, error


# class FacultyService:
#     @staticmethod
#     def fetch_my_advisees(user, sort=None, search=None):
#         advisees, error = FacultyRepo.get_my_advisees(user, sort, search)
#         if error:
#             return None, error
#         return advisees, error


class FacultyService:
    @staticmethod
    def fetch_my_advisees(user, sort=None, search=None, page=1, per_page=10):
        """
        Fetch advisees with optional search, sort, and pagination.
        """
        advisees_qs, error = FacultyRepo.get_my_advisees(user, sort, search)
        if error:
            return None, error

        paginator = Paginator(advisees_qs, per_page)
        advisees_page = paginator.get_page(page)
        return advisees_page, None
