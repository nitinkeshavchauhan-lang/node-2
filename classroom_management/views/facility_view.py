from django.contrib import messages
from django.shortcuts import redirect
from django.shortcuts import render
from services.facility_service import FacilityService


def view_facilities(request):
    facilities, error = FacilityService.get_all_facilities()
    if error:
        messages.error(request, error)
    return render(
        request, "classroom_management/view_facilities.html", {"facilities": facilities}
    )


def create_facility(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        facility, error = FacilityService.create_facility(name, description)
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Facility created successfully.")
        return redirect("view_facilities")
    return render(request, "classroom_management/create_facility.html")


def update_facility(request, facility_id):
    facility, error = FacilityService.get_facility_by_id(facility_id)
    if error:
        messages.error(request, error)
        return redirect("view_facilities")

    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        updated_facility, error = FacilityService.update_facility(
            facility_id, name, description
        )
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Facility updated successfully.")
        return redirect("view_facilities")

    return render(
        request, "classroom_management/update_facility.html", {"facility": facility}
    )


def delete_facility(request, facility_id):
    success, error = FacilityService.delete_facility(facility_id)
    if error:
        messages.error(request, error)
    else:
        messages.success(request, "Facility deleted successfully.")
    return redirect("view_facilities")
