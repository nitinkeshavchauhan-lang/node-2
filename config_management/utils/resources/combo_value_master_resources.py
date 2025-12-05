from import_export import fields

from config_management.models import ComboValueMaster
from study_on_campus.utils.common_classes import BaseImportExportResource

from .widgets import NullableIntegerWidget


class ComboValueMasterResource(BaseImportExportResource):
    sequence_id = fields.Field(
        column_name="Sequence ID",
        attribute="sequence_id",
        widget=NullableIntegerWidget(),
    )

    class Meta:
        model = ComboValueMaster
