from django.urls import path

from curriculum_management.views import curriculum_views
from curriculum_management.views import import_views

urlpatterns = [
    path("view", curriculum_views.view_curriculum, name="view_curriculum"),
    path(
        "bulk-upload-excel/",
        import_views.bulk_upload_excel_view,
        name="bulk_upload_excel",
    ),
    path(
        "check/<str:student_roll_number>/compliance",
        curriculum_views.student_compliance_view,
        name="check-curriculum-compliance",
    ),
]
