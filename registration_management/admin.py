# Register your models here.
from django.contrib import admin
from .models import (
    CourseBatch,
    CourseBatchMember,
    ProgramRegistrationConfig,
    StudentRegistrationMenuMaster,
    StudentCourseRegistrationDetail,
    CourseBatchCreationRequest,
)

from registration_management.utils.admin_builders import (
    StudentCourseRegistrationDetailAdmin,
    CourseBatchCreationRequestAdmin,
)

admin.site.register(StudentRegistrationMenuMaster)

admin.site.register(
    StudentCourseRegistrationDetail, StudentCourseRegistrationDetailAdmin
)
admin.site.register(ProgramRegistrationConfig)
admin.site.register(CourseBatch)
admin.site.register(CourseBatchMember)
admin.site.register(CourseBatchCreationRequest, CourseBatchCreationRequestAdmin)
