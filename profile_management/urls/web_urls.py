from django.urls import path
from profile_management.views import faculty_views

from profile_management.views import student_views


urlpatterns = [
    path(
        "faculty/view/advisees", faculty_views.view_my_advisees, name="view_my_advisees"
    ),
    path(
        "faculty/view/courses",
        faculty_views.view_faculty_courses,
        name="view_faculty_courses",
    ),
    path(
        "view/faculty_advisor",
        student_views.view_faculty_advisor,
        name="view_faculty_advisor",
    ),
]
