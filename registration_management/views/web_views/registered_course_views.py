from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from registration_management.forms import SearchRegisteredCourseForm
from registration_management.services import StudentCourseRegistrationService
from django.contrib import messages
from registration_management.filters import RegisteredCourseFilter


@login_required
def view_registered_courses(request):
    form = SearchRegisteredCourseForm(request.GET or None)
    period = None
    courses = None
    if not form.is_valid():
        return render(
            request,
            "registration_management/view_registered_courses.html",
            {"form": form},
        )
    cleaned_data = form.cleaned_data
    cleaned_data["user"] = request.user
    period = cleaned_data.get("period")
    courses, error = StudentCourseRegistrationService.get_registered_course_from_period(
        form.cleaned_data
    )
    if error:
        messages.error(request, error)
        return render(
            request,
            "registration_management/view_registered_courses.html",
            {"form": form},
        )
    course_filter = RegisteredCourseFilter(request.GET, queryset=courses)

    return render(
        request,
        "registration_management/view_registered_courses.html",
        {
            "form": form,
            "courses": course_filter.qs,
            "period": period,
            "filter": course_filter,
        },
    )
