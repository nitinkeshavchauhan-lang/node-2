from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from profile_management.services.student_faculty_advisor_service import (
    StudentFacultyAdvisorService,
)


@login_required
def view_faculty_advisor(request):
    advisor_details, error = StudentFacultyAdvisorService.get_student_faculty_advisor(
        request.user
    )

    return render(
        request,
        "student/view_faculty_advisor.html",
        {
            "advisor": advisor_details,
            "error": error,
        },
    )
