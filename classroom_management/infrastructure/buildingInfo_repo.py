from classroom_management.models import Building


class BuildingRepository:
    @staticmethod
    def get_all_buildings():
        return Building.objects.all()
