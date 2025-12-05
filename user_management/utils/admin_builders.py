from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin

from user_management.utils.resources import BranchResource
from user_management.utils.resources import DepartmentResource
from user_management.utils.resources import ProgramResource


class DepartmentAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [DepartmentResource]


class ProgramAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [ProgramResource]


class BranchAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [BranchResource]
    search_fields = ["branch_name", "branch_code", "program__program_id"]
