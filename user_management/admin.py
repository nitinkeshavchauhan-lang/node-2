# Register your models here.
from django.contrib import admin

from user_management.models import Branch
from user_management.models import BranchMember
from user_management.models import BranchMembershipType
from user_management.models import Department
from user_management.models import DepartmentMember
from user_management.models import DepartmentMembershipType
from user_management.models import Organization
from user_management.models import Program
from user_management.utils.admin_builders import BranchAdmin
from user_management.utils.admin_builders import DepartmentAdmin
from user_management.utils.admin_builders import ProgramAdmin

admin.site.register(Organization)
admin.site.register(Department, DepartmentAdmin)
admin.site.register(DepartmentMembershipType)
admin.site.register(BranchMembershipType)
admin.site.register(BranchMember)
admin.site.register(DepartmentMember)
admin.site.register(Program, ProgramAdmin)
admin.site.register(Branch, BranchAdmin)
