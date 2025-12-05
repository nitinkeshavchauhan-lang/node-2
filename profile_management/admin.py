from django.contrib import admin


from profile_management.models import FacultyMaster
from profile_management.models import StudentAcademicDetail
from profile_management.models import StudentMaster

from profile_management.utils.admin_builders import FacultyMasterAdmin
from profile_management.utils.admin_builders import StudentMasterAdmin
from profile_management.utils.admin_builders import StudentAcademicDetailAdmin

# Register your models here.
admin.site.register(StudentMaster, StudentMasterAdmin)

admin.site.register(FacultyMaster, FacultyMasterAdmin)
admin.site.register(StudentAcademicDetail, StudentAcademicDetailAdmin)
