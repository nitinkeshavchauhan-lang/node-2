from import_export.widgets import ForeignKeyWidget

from slotbook_management.models import SlotMaster


class SlotMasterWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None"):
            return None
        try:
            return SlotMaster.objects.get(slot_name=value)
        except SlotMaster.DoesNotExist:
            error = f"Slot'{value}' not found in SlotBook."
            _ = error
            slot = SlotMaster.objects.create(slot_name=value)
            return slot


class FacultyMasterWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None"):
            return None
        try:
            return self.model.objects.get(faculty_code=value)
        except self.model.DoesNotExist:
            error = f"Faculty'{value}' not found in FacultyMaster."
            print(error)
            return None


class CourseMasterWidget(ForeignKeyWidget):
    def clean(self, value, row=None, **kwargs):
        if value in (None, "", "None"):
            return None
        try:
            return self.model.objects.get(course_number=value)
        except self.model.DoesNotExist:
            error = f"Course'{value}' not found in CourseMaster."
            print(error)
            return None


class ClassroomWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if value in (None, "", "None"):
            return None
        try:
            return self.model.objects.filter(room_name=value).first()
        except self.model.DoesNotExist as e:
            error = f"Classroom'{value}' not found in Classroom."
            raise ValueError(error) from e
