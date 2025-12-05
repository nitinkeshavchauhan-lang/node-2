# Register your models here.
from django.contrib import admin
from .models.course_grade_models import CourseGrades, CourseGradesHistory
from .models.grade_models import GradeCutoff
from .models.program_grade_config_models import (
    ProgramGradeConfig,
    GradeImprovementConfig,
)
from .models.linear_grade_card_models import SemesterGradeCard

from grade_management.utils.admin_builders import (
    CourseGradeAdmin,
    GradeCutoffAdmin,
    ProgramGradeConfigAdmin,
)

admin.site.register(CourseGrades, CourseGradeAdmin)

admin.site.register(CourseGradesHistory)
admin.site.register(ProgramGradeConfig, ProgramGradeConfigAdmin)
admin.site.register(GradeImprovementConfig)
admin.site.register(GradeCutoff, GradeCutoffAdmin)
admin.site.register(SemesterGradeCard)
# admin.site.register(LinearGradeCard)
# admin.site.register(LinearGradeCardDetail)
