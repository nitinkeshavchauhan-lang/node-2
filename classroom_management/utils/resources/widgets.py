from import_export.widgets import ForeignKeyWidget


class BuildingWidget(ForeignKeyWidget):
    def clean(self, value, row=None, *args, **kwargs):
        if not value:
            return None
        try:
            building = self.model.objects.filter(lookup__icontains=value).first()
            return building
        except self.model.DoesNotExist:
            print(f"{value} Does not exists")
            return None
