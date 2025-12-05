# views/booking_views.py
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render

from classroom_management.services.booking_request_service import BookingService


@login_required
def view_booking_requests(request):
    if request.user.is_department_admin:
        booking_requests, error = BookingService.get_requests_by_admin_department(
            request.user
        )
    else:
        booking_requests, error = BookingService.get_requests_by_user(request.user)

    if error:
        messages.error(request, error)
    return render(
        request,
        "booking/view_booking_requests.html",
        {"booking_requests": booking_requests},
    )


@login_required
def raise_booking_request(request):
    if request.method == "POST":
        form_data = request.POST
        booking_request, error = BookingService.create_booking_request(
            request.user, form_data
        )
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Booking request submitted successfully")
        return redirect("view_booking_requests")

    context = BookingService.get_request_creation_context(request.user)
    return render(request, "booking/raise_booking_request.html", context)


@login_required
def update_booking_request(request, request_id):
    if not request.user.is_department_admin:
        messages.error(request, "Unauthorized")
        return redirect("view_booking_requests")

    booking_request = get_object_or_404(request, request_id=request_id)

    if request.method == "POST":
        form_data = request.POST
        updated, error = BookingService.update_booking_request(
            booking_request, request.user, form_data
        )
        if error:
            messages.error(request, error)
        else:
            messages.success(request, "Booking request updated")
        return redirect("view_booking_requests")

    context = BookingService.get_update_context(booking_request)
    return render(request, "booking/update_booking_request.html", context)


@login_required
def withdraw_booking_request(request, request_id):
    success, error = BookingService.withdraw_request(request.user, request_id)
    if error:
        messages.error(request, error)
    else:
        messages.success(request, "Request withdrawn successfully")
    return redirect("view_booking_requests")


@login_required
def delete_booking_request(request, request_id):
    if not request.user.is_department_admin:
        messages.error(request, "Unauthorized")
        return redirect("view_booking_requests")

    success, error = BookingService.delete_request_by_admin(request_id)
    if error:
        messages.error(request, error)
    else:
        messages.success(request, "Booking request deleted")
    return redirect("view_booking_requests")
