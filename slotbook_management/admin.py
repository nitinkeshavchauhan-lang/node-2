# Register your models here.
from django.contrib import admin

from slotbook_management.utils.admin_builders import SlotMasterAdmin
from slotbook_management.utils.admin_builders import SlotTimingAdmin
from slotbook_management.utils.admin_builders import SlotBookAdmin
from slotbook_management.utils.admin_builders import SlotBookEntryAdmin

from .models import SlotBook
from .models import SlotBookEntry
from .models import SlotMaster
from .models import SlotTiming

admin.site.register(SlotMaster, SlotMasterAdmin)
admin.site.register(SlotBook, SlotBookAdmin)
admin.site.register(SlotBookEntry, SlotBookEntryAdmin)
admin.site.register(SlotTiming, SlotTimingAdmin)
