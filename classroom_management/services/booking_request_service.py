# booking_service.py
from django.core.exceptions import ObjectDoesNotExist

from classroom_management.infrastructure.booking_request_repo import BookingRepo
from classroom_management.infrastructure.classroom_repo import ClassroomRepo
from user_management.models import DepartmentMember


class BookingService:
    @staticmethod
    def create_booking_request(data, user):
        try:
            classroom, _ = ClassroomRepo.get_classroom_by_id(data["preferred_room_id"])
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return None, "Invalid classroom or user"

        if department_member.department.id == classroom.department.id:
            data["booking_request_status"] = "APPROVED"
            data["approved_by"] = department_member
        else:
            data["booking_request_status"] = "PENDING"

        data["booked_by"] = department_member
        data["department"] = department_member.department
        return BookingRepo.create_booking_request(data)

    @staticmethod
    def get_user_booking_requests(user):
        try:
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return [], "Invalid user"

        return BookingRepo.get_booking_requests_by_user(department_member)

    @staticmethod
    def get_admin_department_booking_requests(user):
        try:
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return [], "Invalid user"

        return BookingRepo.get_booking_requests_by_department(
            department_member.department
        )

    @staticmethod
    def update_booking_request(request_id, update_data, user):
        try:
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return None, "Invalid user"

        booking_request, _ = BookingRepo.get_booking_request_by_id(request_id)
        if not booking_request:
            return None, "Booking request not found"

        if booking_request.preferred_room.department != department_member.department:
            return None, "Unauthorized to update this request"

        if "alternate_room_id" in update_data:
            alternate_room, _ = ClassroomRepo.get_classroom_by_id(
                update_data["alternate_room_id"]
            )
            if not alternate_room:
                return None, "Invalid alternate room"
            update_data["preferred_room"] = alternate_room

        update_data["approved_by"] = department_member
        return BookingRepo.update_booking_request(request_id, update_data)

    @staticmethod
    def withdraw_booking_request(request_id, user):
        try:
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return None, "Invalid user"

        booking_request, _ = BookingRepo.get_booking_request_by_id(request_id)
        if not booking_request or booking_request.booked_by != department_member:
            return None, "Unauthorized or invalid request"

        return BookingRepo.update_booking_request(
            request_id, {"booking_request_status": "WITHDRAWN"}
        )

    @staticmethod
    def delete_booking_request(request_id, user):
        try:
            department_member = DepartmentMember.objects.get(member=user)
        except ObjectDoesNotExist:
            return "Invalid user"

        booking_request, _ = BookingRepo.get_booking_request_by_id(request_id)
        if not booking_request:
            return "Booking request not found"

        if booking_request.preferred_room.department != department_member.department:
            return "Unauthorized to delete this request"

        return BookingRepo.delete_booking_request(request_id)
