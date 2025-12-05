from django.contrib import admin

from course_management.models import CourseMaster
from course_management.models import CourseSemesterMapping
from course_management.models import CourseType
from course_management.models import EquivalenceGroup
from course_management.models import EquivalenceGroupCourse
from course_management.models import RequisiteGroup
from course_management.models import RequisiteGroupCourse
from course_management.utils.admin_builders import CourseAdmin
from course_management.utils.admin_builders import CourseMappingAdmin
from course_management.utils.admin_builders import CourseTypeAdmin
from course_management.models import Basket
from course_management.models import BasketSemesterMapping

# Register your models here.
admin.site.register(CourseMaster, CourseAdmin)
admin.site.register(CourseType, CourseTypeAdmin)
admin.site.register(CourseSemesterMapping, CourseMappingAdmin)
admin.site.register(RequisiteGroup)
admin.site.register(RequisiteGroupCourse)
admin.site.register(EquivalenceGroup)
admin.site.register(EquivalenceGroupCourse)
admin.site.register(Basket)
admin.site.register(BasketSemesterMapping)
