from classroom_management.models import BookingRequest
from classroom_management.models import Classroom


class BookingRepo:
    @staticmethod
    def get_all():
        try:
            return BookingRequest.objects.all(), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_by_user(user):
        try:
            return BookingRequest.objects.filter(booked_by=user), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_by_department(department):
        try:
            return BookingRequest.objects.filter(department=department), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def create(data):
        try:
            booking = BookingRequest.objects.create(**data)
            return booking, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_by_id(booking_id):
        try:
            return BookingRequest.objects.get(id=booking_id), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def update(booking, data):
        try:
            for field, value in data.items():
                setattr(booking, field, value)
            booking.save()
            return booking, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def delete(booking):
        try:
            booking.delete()
            return True, None
        except Exception as e:
            return False, str(e)


class ClassroomRepo:
    @staticmethod
    def get_similar_classroom(department, capacity_required):
        try:
            classroom = Classroom.objects.filter(
                department=department, seating_capacity__gte=capacity_required
            ).first()
            return classroom, None
        except Exception as e:
            return None, str(e)
