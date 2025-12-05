from classroom_management.models import Facility


class FacilityRepo:
    @staticmethod
    def create_facility(name, description):
        try:
            return Facility.objects.create(name=name, description=description), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_all_facilities():
        try:
            return Facility.objects.all(), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_facility_by_id(facility_id):
        try:
            return Facility.objects.get(id=facility_id), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def update_facility(facility_id, name, description):
        try:
            facility = Facility.objects.get(id=facility_id)
            facility.name = name
            facility.description = description
            facility.save()
            return facility, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def delete_facility(facility_id):
        try:
            facility = Facility.objects.get(id=facility_id)
            facility.delete()
            return True, None
        except Exception as e:
            return False, str(e)
