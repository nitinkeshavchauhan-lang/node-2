from django.contrib import admin

from batch_management.models import Batch
from batch_management.models import BatchCurriculum

# Register your models here.
admin.site.register(Batch)
admin.site.register(BatchCurriculum)
