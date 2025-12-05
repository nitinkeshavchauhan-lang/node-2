from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin
from .resources import SemesterResource


from config_management.utils.resources import ComboValueMasterResource
from config_management.utils.resources.menu_master_resources import MenuMasterResource


class ComboValueMasterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("key_text", "value_text", "combo_name")
    resource_classes = [ComboValueMasterResource]
    list_display = ("combo_name", "key_text", "value_text", "sequence_id")
    list_filter = ("combo_name",)


class SemesterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [SemesterResource]


class MenuMasterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [MenuMasterResource]
