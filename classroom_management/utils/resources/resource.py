from import_export import fields, resources
from import_export.widgets import ForeignKeyWidget
from study_on_campus.utils.common_classes import BaseImportExportResource

from classroom_management.models import (
    Building,
    Classroom,
    Facility,
    ClassroomFacilities,
)
from user_management.models import Department

from .widgets import BuildingWidget


class BuildingResource(resources.ModelResource):
    class Meta:
        model = Building
        import_id_fields = ()
        fields = ("name", "location", "lookup", "latitude", "longitude")


class FacilityResource(BaseImportExportResource):
    class Meta:
        model = Facility


class ClassroomResource(BaseImportExportResource):
    building = fields.Field(
        attribute="building",
        column_name="building",
        widget=BuildingWidget(Building, "lookup"),
    )
    department = fields.Field(
        attribute="department",
        column_name="department",
        widget=ForeignKeyWidget(Department, "department_code"),
    )

    class Meta:
        model = Classroom
        import_id_fields = ()
        fields = (
            "room_name",
            "department",
            "building",
            "floor",
            "size",
            "seating_capacity",
            "room_type",
            "status",
        )


class ClassroomFacilitiesResource(BaseImportExportResource):
    classroom = fields.Field(
        attribute="classroom",
        column_name="classroom",
        widget=ForeignKeyWidget(Classroom, "room_name"),
    )
    facility = fields.Field(
        attribute="facility",
        column_name="facility",
        widget=ForeignKeyWidget(Facility, "name"),
    )

    class Meta:
        model = ClassroomFacilities
        import_id_fields = ()
        fields = (
            "department",
            "classroom",
            "facility",
            "status",
        )
