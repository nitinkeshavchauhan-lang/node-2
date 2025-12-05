from django import forms
from config_management.models import PeriodMaster
from course_management.models import CourseMaster
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit
from slotbook_management.models import SlotMaster
from profile_management.models import FacultyMaster


class SearchRegisteredCourseForm(forms.Form):
    period = forms.ModelChoiceField(
        queryset=PeriodMaster.objects.all(), required=False, label="Period"
    )

    class Meta:
        fields = ["period"]


class CourseBatchCreationRequestForm(forms.Form):
    period = forms.ModelChoiceField(
        queryset=PeriodMaster.objects.all(), required=True, label="Period"
    )
    slot = forms.ModelChoiceField(
        queryset=SlotMaster.objects.none(), required=True, label="Slot"
    )
    course = forms.ModelChoiceField(
        queryset=CourseMaster.objects.none(), required=True, label="Course"
    )
    faculty = forms.ModelChoiceField(
        queryset=FacultyMaster.objects.none(), required=True, label="Faculty"
    )
    number_of_batches = forms.IntegerField(required=True, label="Number of Batches")
    students_per_batch = forms.IntegerField(required=True, label="Students per Batch")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        data = self.data or None
        if not data:
            return

        period_id = data.get("period")
        slot_id = data.get("slot")
        course_id = data.get("course")
        faculty_id = data.get("faculty")

        if period_id:
            self.fields["slot"].queryset = SlotMaster.objects.filter(id=slot_id)
        if slot_id:
            self.fields["course"].queryset = CourseMaster.objects.filter(id=course_id)
        if course_id:
            self.fields["faculty"].queryset = FacultyMaster.objects.filter(
                id=faculty_id
            ).distinct()

        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.layout = Layout(
            Row(
                Column("period", css_class="col-md-2"),
                Column("slot", css_class="col-md-2"),
                Column("course", css_class="col-md-2"),
                Column("faculty", css_class="col-md-2"),
                Column("number_of_batches", css_class="col-md-2"),
                Column("students_per_batch", css_class="col-md-2"),
            ),
            Submit("submit", "Create Batch", css_class="btn btn-primary mt-3"),
        )
