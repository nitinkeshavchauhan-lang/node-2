from slotbook_management.models import SlotBookEntry


class SlotBookEntryRepo:
    @staticmethod
    def filter_slotbook_entry_by_fields(filters):
        try:
            slotbook_entry = SlotBookEntry.objects.filter(**filters)
            return slotbook_entry, None
        except Exception as e:
            return None, str(e)
