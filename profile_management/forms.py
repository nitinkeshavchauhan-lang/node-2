# faculty_management/forms.py
from django import forms
from config_management.models import PeriodMaster


class FacultyCourseFilterForm(forms.Form):
    period = forms.ModelChoiceField(
        queryset=PeriodMaster.objects.all(),
        required=False,
        label="Period",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
