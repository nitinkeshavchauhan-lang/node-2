from django.urls import path
from registration_management.views import (
    registered_course_views,
    course_batch_management_views,
)

urlpatterns = [
    path(
        "courses",
        registered_course_views.view_registered_courses,
        name="view_registered_courses",
    ),
    path(
        "batch-creation-request",
        course_batch_management_views.create_batch_request,
        name="create_batch_request",
    ),
    path(
        "ajax/dependent-data/",
        course_batch_management_views.get_dependent_data,
        name="get_dependent_data",
    ),
]
