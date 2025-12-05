from django.contrib import admin

from config_management.utils.admin_builders import (
    ComboValueMasterAdmin,
    SemesterAdmin,
    MenuMasterAdmin,
)
from .models import Semester, ComboValueMaster, PeriodMaster, MenuMaster
# Register your models here.

admin.site.register(ComboValueMaster, ComboValueMasterAdmin)
admin.site.register(Semester, SemesterAdmin)
admin.site.register(PeriodMaster)
admin.site.register(MenuMaster, MenuMasterAdmin)
