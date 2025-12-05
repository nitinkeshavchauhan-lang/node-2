from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from registration_management.forms import CourseBatchCreationRequestForm
from slotbook_management.models import SlotBookEntry
from registration_management.services import CourseBatchCreationService
from django.contrib import messages


def get_dependent_data(request):
    data_type = request.GET.get("type")
    if data_type == "slot":
        period_id = request.GET.get("period_id")
        slots = (
            SlotBookEntry.objects.filter(slot_book__period__id=period_id)
            .values("slot__id", "slot__slot_name")
            .distinct()
        )
        results = [{"id": s["slot__id"], "name": s["slot__slot_name"]} for s in slots]
        return JsonResponse({"results": results})
    elif data_type == "course":
        period_id = request.GET.get("period_id")
        slot_id = request.GET.get("slot_id")
        courses = (
            SlotBookEntry.objects.filter(
                slot__id=slot_id, slot_book__period__id=period_id
            )
            .values("course_number__id", "course_number__course_number")
            .distinct()
        )
        results = [
            {"id": c["course_number__id"], "name": c["course_number__course_number"]}
            for c in courses
        ]
        return JsonResponse({"results": results})
    elif data_type == "faculty":
        period_id = request.GET.get("period_id")
        slot_id = request.GET.get("slot_id")
        course_id = request.GET.get("course_id")
        faculties = (
            SlotBookEntry.objects.filter(
                slot__id=slot_id,
                slot_book__period__id=period_id,
                course_number__id=course_id,
            )
            .values("faculty__id", "faculty__user__first_name")
            .distinct()
        )
        results = [
            {"id": f["faculty__id"], "name": f["faculty__user__first_name"]}
            for f in faculties
        ]
        return JsonResponse({"results": results})
    return JsonResponse({"results": []})


@login_required
def create_batch_request(request):
    if request.method == "POST":
        form = CourseBatchCreationRequestForm(request.POST)
        if not form.is_valid():
            messages.error(request, "Invalid form data")
            return render(
                request,
                "registration_management/create_batch_request.html",
                {"form": form},
            )
        form.cleaned_data["created_by"] = request.user
        _, error = CourseBatchCreationService.create_course_batch_creation(
            form.cleaned_data
        )
        if error:
            messages.error(request, error)
            return render(
                request,
                "registration_management/create_batch_request.html",
                {"form": form},
            )
        messages.success(request, "Batch request created successfully")
        return render(
            request,
            "registration_management/create_batch_request.html",
            {"form": CourseBatchCreationRequestForm()},
        )
    else:
        form = CourseBatchCreationRequestForm()
    return render(
        request, "registration_management/create_batch_request.html", {"form": form}
    )
