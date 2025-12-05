from django.shortcuts import render
from user_management.utils.decorators import role_required
from profile_management.services import FacultyService
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from profile_management.models import FacultyMaster
from profile_management.forms import FacultyCourseFilterForm
from config_management.models import PeriodMaster
from django.core.paginator import Paginator
from profile_management.infrastructure.faculty_course_repo import FacultyCourseRepo


@role_required("Faculty", strict=False)
def view_my_advisees(request):
    sort = request.GET.get("sort")
    search = request.GET.get("search", "").strip()
    page = request.GET.get("page", 1)

    advisees, error = FacultyService.fetch_my_advisees(
        request.user, sort, search, page, per_page=10
    )
    if error:
        messages.error(request, error)
        return render(
            request, "faculty/view_my_advisees.html", {"advisees": None, "error": error}
        )
    return render(
        request,
        "faculty/view_my_advisees.html",
        {"advisees": advisees, "search": search, "sort": sort},
    )


@login_required
def view_faculty_courses(request):
    try:
        faculty = FacultyMaster.objects.get(user=request.user)
    except FacultyMaster.DoesNotExist:
        messages.error(request, "You are not registered as faculty.")
        return render(request, "faculty/view_faculty_courses.html")

    form = FacultyCourseFilterForm(request.GET or None)
    period = None
    courses = None
    if form.is_valid() and form.cleaned_data.get("period"):
        period = form.cleaned_data.get("period")
    else:
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            periodId = request.GET.get("periodId")
            period = PeriodMaster.objects.filter(id=periodId).first()
        else:
            period = PeriodMaster.objects.order_by("-period_start_date").first()
            if form.fields.get("period"):
                form.fields["period"].initial = period

    courses, error = FacultyCourseRepo.get_courses_by_faculty(faculty, period)
    if error:
        messages.error(request, error)
        courses = []

    for entry in courses:
        semesters = entry.course_number.coursesemestermapping_set.all()
        entry.unique_semesters = list({s.semester.semester for s in semesters})

    student_page_size = 10
    student_page_number = request.GET.get("student_page", 1)

    for entry in courses:
        student_list = entry.course_registration_details.all()
        if student_list.exists():
            paginator = Paginator(student_list, student_page_size)
            entry.students_page_obj = paginator.get_page(student_page_number)

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        entry_id = request.GET.get("entry_id")

        slotbook_entry = next((e for e in courses if str(e.id) == entry_id), None)
        if slotbook_entry:
            return render(
                request,
                "partials/student_table.html",
                {"slotbook_entry": slotbook_entry},
            )

    sort_by = request.GET.get("sort", "")
    if sort_by in ["course_number", "-course_number", "course_name", "-course_name"]:
        if "course_name" in sort_by:
            courses = sorted(
                courses,
                key=lambda x: x.course_number.course_name.lower(),
                reverse=sort_by.startswith("-"),
            )
        else:
            courses = sorted(
                courses,
                key=lambda x: x.course_number.course_number.lower(),
                reverse=sort_by.startswith("-"),
            )

    page_size = int(request.GET.get("page_size", 10))
    paginator = Paginator(courses, page_size)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "faculty/view_faculty_courses.html",
        {
            "form": form,
            "courses": page_obj,
            "period": period,
            "page_obj": page_obj,
            "page_size": page_size,
            "sort_by": sort_by,
        },
    )
