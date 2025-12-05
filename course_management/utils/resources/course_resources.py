from import_export import fields
from import_export.widgets import ForeignKeyWidget

from course_management.models import CourseMaster
from course_management.models import CourseType
from curriculum_management.models import Category
from study_on_campus.utils.common_classes import BaseImportExportResource
from user_management.models import Department

from .widgets import MultiFormatDateWidget


class CourseResource(BaseImportExportResource):
    department = fields.Field(
        attribute="department",
        column_name="department",
        widget=ForeignKeyWidget(Department, "department_code"),
    )
    course_type = fields.Field(
        attribute="course_type",
        column_name="course_type",
        widget=ForeignKeyWidget(CourseType, "type_code"),
    )
    ctf_course_category = fields.Field(
        attribute="ctf_course_category",
        column_name="ctf_course_category",
        widget=ForeignKeyWidget(Category, "category_code"),
    )
    withdrawal_date = fields.Field(
        attribute="withdrawal_date",
        column_name="withdrawal_date",
        widget=MultiFormatDateWidget(),
    )
    approval_date = fields.Field(
        attribute="approval_date",
        column_name="approval_date",
        widget=MultiFormatDateWidget(),
    )
    date_of_approval_by_dcc = fields.Field(
        attribute="date_of_approval_by_dcc",
        column_name="date_of_approval_by_dcc",
        widget=MultiFormatDateWidget(),
    )
    date_of_approval_by_bac = fields.Field(
        attribute="date_of_approval_by_bac",
        column_name="date_of_approval_by_bac",
        widget=MultiFormatDateWidget(),
    )
    submission_date = fields.Field(
        attribute="submission_date",
        column_name="submission_date",
        widget=MultiFormatDateWidget(),
    )
    to_take_effect_from = fields.Field(
        attribute="to_take_effect_from",
        column_name="to_take_effect_from",
        widget=MultiFormatDateWidget(),
    )

    class Meta:
        model = CourseMaster


class CourseTypeResource(BaseImportExportResource):
    class Meta:
        model = CourseType
