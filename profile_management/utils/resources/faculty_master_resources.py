from django.contrib.auth.models import Group
from django.contrib.auth.models import User
from import_export import fields
from import_export.widgets import ForeignKeyWidget

from profile_management.models import FacultyMaster
from study_on_campus.utils.common_classes import BaseImportExportResource
from user_management.models import Department


class FacultyMasterResource(BaseImportExportResource):
    user = fields.Field(
        column_name="login_name",
        attribute="user",
        widget=ForeignKeyWidget(User, "username"),
    )
    first_name = fields.Field(
        column_name="first_name",
        attribute="first_name",
    )
    last_name = fields.Field(
        column_name="last_name",
        attribute="last_name",
    )
    email = fields.Field(
        column_name="email",
        attribute="email",
    )
    department_code = fields.Field(
        attribute="department_code",
        column_name="department_code",
        widget=ForeignKeyWidget(Department, "department_code"),
    )

    def before_import_row(self, row, **kwargs):
        username = row.get("login_name")
        first_name = str(row.get("first_name", "")).lower().title()
        if username and not User.objects.filter(username=username).exists():
            user = User.objects.create(
                username=username,
                email=row.get("email", ""),
                first_name=first_name,
                last_name=row.get("last_name", ""),
            )
            group, _ = Group.objects.get_or_create(name="Faculty")
            user.groups.add(group)
            user.save()

    class Meta:
        model = FacultyMaster
