from django.contrib import messages
from django.shortcuts import redirect
from django.shortcuts import render

from classroom_management.services.classroom_service import ClassroomService


def view_classrooms(request):
    classrooms, error = ClassroomService.fetch_all_classrooms()
    if error:
        messages.error(request, error)
    return render(
        request, "classroom_management/view_classrooms.html", {"classrooms": classrooms}
    )


def create_classroom(request):
    facilities, _ = ClassroomService.fetch_all_facilities()
    if request.method == "POST":
        data = {
            "room_name": request.POST.get("room_name"),
            "building_id": request.POST.get("building"),
            "floor": request.POST.get("floor"),
            "size": request.POST.get("size"),
            "seating_capacity": request.POST.get("seating_capacity"),
            "room_type": request.POST.get("room_type"),
            "status": request.POST.get("status"),
            "department_id": request.POST.get("department") or None,
        }

        # Parse facilities
        facility_ids_status_dict = {
            fid: request.POST.get(f"facility_status_{fid}")
            for fid in request.POST.getlist("facilities")
        }

        classroom, error = ClassroomService.create_classroom(
            data, facility_ids_status_dict
        )
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Classroom created successfully.")
        return redirect("view_classrooms")

    return render(
        request,
        "classroom_management/create_classroom.html",
        {"facilities": facilities},
    )


def update_classroom(request, classroom_id):
    classroom, error = ClassroomService.fetch_classroom_by_id(classroom_id)
    facilities, _ = ClassroomService.fetch_all_facilities()
    if error:
        messages.error(request, error)
        return redirect("view_classrooms")

    if request.method == "POST":
        data = {
            "room_name": request.POST.get("room_name"),
            "building_id": request.POST.get("building"),
            "floor": request.POST.get("floor"),
            "size": request.POST.get("size"),
            "seating_capacity": request.POST.get("seating_capacity"),
            "room_type": request.POST.get("room_type"),
            "status": request.POST.get("status"),
            "department_id": request.POST.get("department") or None,
        }

        facility_ids_status_dict = {
            fid: request.POST.get(f"facility_status_{fid}")
            for fid in request.POST.getlist("facilities")
        }

        updated, error = ClassroomService.update_classroom(
            classroom_id, data, facility_ids_status_dict
        )
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Classroom updated successfully.")
        return redirect("view_classrooms")

    return render(
        request,
        "classroom_management/update_classroom.html",
        {"classroom": classroom, "facilities": facilities},
    )


def delete_classroom(request, classroom_id):
    success, error = ClassroomService.delete_classroom(classroom_id)
    if error:
        messages.error(request, error)
    else:
        messages.success(request, "Classroom deleted successfully.")
    return redirect("view_classrooms")
