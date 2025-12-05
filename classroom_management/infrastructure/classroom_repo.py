from django.db import transaction

from classroom_management.models import Classroom
from classroom_management.models import ClassroomFacilities
from classroom_management.models import Facility


class ClassroomRepo:
    @staticmethod
    def get_all_classrooms():
        try:
            return Classroom.objects.select_related(
                "building", "department"
            ).prefetch_related("facilities").all(), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_classroom_by_id(classroom_id):
        try:
            return Classroom.objects.get(id=classroom_id), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    @transaction.atomic
    def create_classroom(data, facility_ids_status_dict):
        try:
            classroom = Classroom.objects.create(**data)
            for fid, status in facility_ids_status_dict.items():
                ClassroomFacilities.objects.create(
                    classroom=classroom, facility_id=fid, status=status
                )
            return classroom, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    @transaction.atomic
    def update_classroom(classroom_id, data, facility_ids_status_dict):
        try:
            classroom = Classroom.objects.get(id=classroom_id)
            for key, value in data.items():
                setattr(classroom, key, value)
            classroom.save()

            # Clear existing facilities and re-add
            ClassroomFacilities.objects.filter(classroom=classroom).delete()
            for fid, status in facility_ids_status_dict.items():
                ClassroomFacilities.objects.create(
                    classroom=classroom, facility_id=fid, status=status
                )
            return classroom, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def delete_classroom(classroom_id):
        try:
            classroom = Classroom.objects.get(id=classroom_id)
            classroom.delete()
            return True, None
        except Exception as e:
            return False, str(e)

    @staticmethod
    def get_all_facilities():
        try:
            return Facility.objects.all(), None
        except Exception as e:
            return None, str(e)
