from import_export.admin import ImportExportActionModelAdmin, ImportExportModelAdmin

from classroom_management.utils.resources.resource import (
    BuildingResource,
    FacilityResource,
    ClassroomResource,
    ClassroomFacilitiesResource,
)


class BuildingAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [BuildingResource]


class FacilityAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [FacilityResource]


class ClassroomAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    search_fields = ("room_name",)
    resource_classes = [ClassroomResource]


class ClassroomFacilitiesAdmin(ImportExportModelAdmin, ImportExportActionModelAdmin):
    resource_classes = [ClassroomFacilitiesResource]
