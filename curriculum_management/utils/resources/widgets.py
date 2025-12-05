from import_export.widgets import ForeignKeyWidget

from curriculum_management.models import CurriculumCategoryCreditDistribution


class DerivedCCDWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        try:
            return CurriculumCategoryCreditDistribution.objects.get(
                id=row["category_credit_distribution"]
            )
        except CurriculumCategoryCreditDistribution.DoesNotExist:
            return None
