from django.urls import path
from classroom_management.views import import_views

urlpatterns = [
    path(
        "bulk-upload-excel/",
        import_views.bulk_upload_classroom_excel_view,
        name="bulk_upload_classroom_excel",
    ),
]
