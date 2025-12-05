# Register your models here.
from django.contrib import admin

from curriculum_management.utils.admin_builders import CategoryAdmin
from curriculum_management.utils.admin_builders import CurriculumAdmin
from curriculum_management.utils.admin_builders import (
    CurriculumCategoryCreditDistributionAdmin,
)
from curriculum_management.utils.admin_builders import (
    SemesterCurriculumCategoryCreditDistributionAdmin,
)

from .models import Category
from .models import Curriculum
from .models import CurriculumCategoryCreditDistribution

from .models import SemesterCurriculumCategoryCreditDistribution

admin.site.register(Category, CategoryAdmin)
admin.site.register(Curriculum, CurriculumAdmin)

admin.site.register(
    CurriculumCategoryCreditDistribution, CurriculumCategoryCreditDistributionAdmin
)
admin.site.register(
    SemesterCurriculumCategoryCreditDistribution,
    SemesterCurriculumCategoryCreditDistributionAdmin,
)
