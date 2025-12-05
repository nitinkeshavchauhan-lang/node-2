from django.db.models import Prefetch

from course_management.models import CourseSemesterMapping, BasketSemesterMapping
from curriculum_management.models import CurriculumCategoryCreditDistribution
from curriculum_management.models import SemesterCurriculumCategoryCreditDistribution


class CreditInfoRepo:
    @staticmethod
    def get_credit_distribution_by_curriculum(curriculum):
        try:
            return CurriculumCategoryCreditDistribution.objects.filter(
                curriculum=curriculum
            ).prefetch_related("category").order_by("category__order"), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_semester_wise_credit_distribution_by_curriculum(curriculum):
        try:
            return SemesterCurriculumCategoryCreditDistribution.objects.filter(
                category_credit_distribution__curriculum=curriculum
            ).order_by("semester__semester_name").select_related(
                "semester",
                "category_credit_distribution__category",
            ).prefetch_related(
                Prefetch(
                    "course_mapping",
                    queryset=CourseSemesterMapping.objects.select_related("course"),
                    to_attr="mapped_courses",
                ),
                Prefetch(
                    "basket_mapping",
                    queryset=BasketSemesterMapping.objects.select_related("basket"),
                    to_attr="mapped_baskets",
                ),
            ), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_category_distributions_by_curriculum(curriculum):
        try:
            return CurriculumCategoryCreditDistribution.objects.filter(
                curriculum=curriculum
            ).select_related("category").order_by("category__order"), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_semester_wise_credit_distribution_by_fields(fields):
        try:
            return SemesterCurriculumCategoryCreditDistribution.objects.filter(
                **fields
            ), None
        except Exception as e:
            return None, str(e)
