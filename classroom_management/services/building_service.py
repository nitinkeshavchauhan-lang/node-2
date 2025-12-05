from infrastructure.buildingInfo_repo import BuildingRepository


class BuildingService:
    def get_all_buildings(self):
        return BuildingRepository.get_all_buildings()
