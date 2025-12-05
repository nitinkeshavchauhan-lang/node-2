# admin.py
from import_export.admin import ImportExportActionModelAdmin
from import_export.admin import ImportExportModelAdmin

from slotbook_management.utils.resources.slot_resources import SlotMasterResource
from slotbook_management.utils.resources.slot_resources import SlotTimingResource
from slotbook_management.utils.resources.slot_resources import SlotBookResource
from slotbook_management.utils.resources.slot_resources import SlotBookEntryResource


class SlotMasterAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("slot_name",)
    resource_classes = [SlotMasterResource]


class SlotTimingAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("slot__slot_name",)
    resource_classes = [SlotTimingResource]


class SlotBookAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("name",)
    resource_classes = [SlotBookResource]


class SlotBookEntryAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("slot_book__name", "course_number__course_number")
    resource_classes = [SlotBookEntryResource]
