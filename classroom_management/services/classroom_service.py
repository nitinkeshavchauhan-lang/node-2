from classroom_management.infrastructure.classroom_repo import ClassroomRepo


class ClassroomService:
    @staticmethod
    def fetch_all_classrooms():
        return ClassroomRepo.get_all_classrooms()

    @staticmethod
    def fetch_classroom_by_id(classroom_id):
        return ClassroomRepo.get_classroom_by_id(classroom_id)

    @staticmethod
    def create_classroom(data, facility_ids_status_dict):
        return ClassroomRepo.create_classroom(data, facility_ids_status_dict)

    @staticmethod
    def update_classroom(classroom_id, data, facility_ids_status_dict):
        return ClassroomRepo.update_classroom(
            classroom_id, data, facility_ids_status_dict
        )

    @staticmethod
    def delete_classroom(classroom_id):
        return ClassroomRepo.delete_classroom(classroom_id)

    @staticmethod
    def fetch_all_facilities():
        return ClassroomRepo.get_all_facilities()
