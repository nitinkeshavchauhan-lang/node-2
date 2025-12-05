from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from course_management.services.department_courses_services import (
    DepartmentCoursesService,
)
from slotbook_management.models.slot_book_models import SlotBookEntry
from course_management.forms.forms import FilterDepartmentCourseForm
from user_management.utils.constants.model_constants import MemberShipChoices
from course_management.filters import DepartmentCourseFilter


@login_required
def view_department_courses(request):
    current_role = request.session.get("current_role", None)
    if not current_role or current_role != MemberShipChoices.HEAD_OF_DEPARTMENT.value:
        messages.error(request, "You are not authorized to view this page.")
        return render(request, "courses/view_department_courses.html")

    form = FilterDepartmentCourseForm(request.GET or None)
    period = form.cleaned_data.get("period") if form.is_valid() else None
    slotbook_entries, error = DepartmentCoursesService.get_department_courses(
        request.user, current_role, period
    )

    if error:
        messages.error(request, error)
        slotbook_entries = SlotBookEntry.objects.none()

    course_filter = DepartmentCourseFilter(request.GET, queryset=slotbook_entries)
    filtered_qs = course_filter.qs.prefetch_related(
        "course_number__coursesemestermapping_set__semester__semester"
    )

    for entry in filtered_qs:
        semesters = entry.course_number.coursesemestermapping_set.all()
        entry.unique_semesters = list({s.semester.semester for s in semesters})

    student_page_size = 10  # number of students per modal page
    student_page_number = request.GET.get("student_page", 1)  # page number for modal

    for entry in filtered_qs:
        student_list = entry.course_registration_details.all()
        if student_list.exists():
            paginator = Paginator(student_list, student_page_size)
            entry.students_page_obj = paginator.get_page(student_page_number)

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        entry_id = request.GET.get("entry_id")
        slotbook_entry = next((e for e in filtered_qs if str(e.id) == entry_id), None)
        if slotbook_entry:
            return render(
                request,
                "partials/student_table.html",
                {"slotbook_entry": slotbook_entry},
            )

    sort_by = DepartmentCourseFilter(request.GET, queryset=slotbook_entries)
    # filtered_qs = course_filter.qs.prefetch_related(
    #     "course_number__coursesemestermapping_set__semester__semester"
    # )
    page_size = int(request.GET.get("page_size", 10))
    paginator = Paginator(filtered_qs, page_size)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(
        request,
        "courses/view_department_courses.html",
        {
            "slotbook_entries": page_obj,
            "form": form,
            "filter": course_filter,
            "page_obj": page_obj,
            "page_size": page_size,
            "sort_by": sort_by,
        },
    )
