# Create your views here.
from django.http import JsonResponse
from services.building_service import BuildingService


def get_all_buildings(request):
    service = BuildingService()
    buildings = service.get_all_buildings()

    result = []
    for building in buildings:
        result.append(
            {
                "id": building.id,
                "name": building.name,
                "location": building.location,
                "latitude": building.latitude,
                "longitude": building.longitude,
                "image": building.image.url if building.image else None,
            }
        )

    return JsonResponse({"buildings": result}, safe=False)
