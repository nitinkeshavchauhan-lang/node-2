from infrastructure.facility_repo import FacilityRepo


class FacilityService:
    @staticmethod
    def create_facility(name, description):
        return FacilityRepo.create_facility(name, description)

    @staticmethod
    def get_all_facilities():
        return FacilityRepo.get_all_facilities()

    @staticmethod
    def get_facility_by_id(facility_id):
        return FacilityRepo.get_facility_by_id(facility_id)

    @staticmethod
    def update_facility(facility_id, name, description):
        return FacilityRepo.update_facility(facility_id, name, description)

    @staticmethod
    def delete_facility(facility_id):
        return FacilityRepo.delete_facility(facility_id)
