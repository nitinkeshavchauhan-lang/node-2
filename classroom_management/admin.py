from django.contrib import admin

# Register your models here.
from classroom_management.models import BookingRequest
from classroom_management.models import Building
from classroom_management.models import Classroom
from classroom_management.models import ClassroomFacilities
from classroom_management.models import Facility

from classroom_management.utils.admin_builders import (
    BuildingAdmin,
    FacilityAdmin,
    ClassroomAdmin,
    ClassroomFacilitiesAdmin,
)


admin.site.register(BookingRequest)
# admin.site.register(Classroom)
# admin.site.register(Building)
# admin.site.register(Facility)
# admin.site.register(ClassroomFacilities)

admin.site.register(Building, BuildingAdmin)
admin.site.register(Facility, FacilityAdmin)
admin.site.register(Classroom, ClassroomAdmin)
admin.site.register(ClassroomFacilities, ClassroomFacilitiesAdmin)
