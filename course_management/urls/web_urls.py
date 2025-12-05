from django.urls import path
from course_management.views import department_courses_view

urlpatterns = [
    path(
        "courses",
        department_courses_view.view_department_courses,
        name="view_department_courses",
    )
]
