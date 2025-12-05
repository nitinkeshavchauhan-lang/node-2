# Create your views here.
from django.contrib import messages
from django.shortcuts import render

from curriculum_management.services import CurriculumService


def view_curriculum(request):
    if request.session["current_role"] == "Student":
        curricula, error = CurriculumService.fetch_all_student_curricula(request.user)
    else:
        curricula, error = CurriculumService.fetch_all_batch_curriculum()
    curriculum_id = request.GET.get("curriculum_id")
    compliance_mode = request.GET.get("compliance_mode") == "true"
    selected_curriculum = None
    overall_credit_info = []
    semester_wise_credit_info = []
    category_list = []
    semester_credit_map = {}
    compliance = None
    if error:
        messages.error(request, error)
        return render(request, "curriculum/view_curriculum.html", {"error": error})

    if curriculum_id:
        selected_curriculum = next(
            (curr for curr in curricula if str(curr.curriculum.id) == curriculum_id),
            None,
        )

        overall_credit_info, error = (
            CurriculumService.fetch_credit_info_from_curriculum_id(curriculum_id)
        )

        if error:
            messages.error(request, error)
            return render(request, "curriculum/view_curriculum.html", {"error": error})
        semester_wise_credit_info, pivot_data, error = (
            CurriculumService.fetch_semester_wise_credit_info_from_curriculum_id(
                curriculum_id
            )
        )

        if error:
            messages.error(request, error)
            return render(request, "curriculum/view_curriculum.html", {"error": error})

        category_list = pivot_data["category_list"]
        semester_credit_map = pivot_data["semester_credit_map"]
        if error:
            messages.error(request, error)
    has_course_mappings = any(
        sem_data.get("courses")
        for sem_data in semester_credit_map.values()
        if semester_credit_map
    )
    if compliance_mode:
        compliance, error = CurriculumService.check_curriculum_compliance(
            request.user.username
        )
        if error:
            messages.error(request, error)
    return render(
        request,
        "curriculum/view_curriculum.html",
        {
            "curricula": curricula,
            "selected_curriculum": selected_curriculum,
            "selected_curriculum_id": curriculum_id,
            "overall_credit_info": overall_credit_info,
            "semester_wise_credit_info": semester_wise_credit_info,
            "category_list": category_list,
            "semester_credit_map": semester_credit_map,
            "has_course_mappings": has_course_mappings,
            "compliance": compliance,
            "compliance_mode": compliance_mode,
        },
    )


def student_compliance_view(request, student_roll_number):
    compliance_data, error = CurriculumService.check_curriculum_compliance(
        student_roll_number
    )

    if error:
        messages.error(request, error)
        return render(request, "partials/compliance_content.html")
    return render(
        request,
        "partials/compliance_content.html",
        {
            "compliance": compliance_data,
        },
    )
