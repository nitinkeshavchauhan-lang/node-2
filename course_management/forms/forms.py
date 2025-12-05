from django import forms
from config_management.models import PeriodMaster


# class FilterDepartmentCourseForm(forms.Form):
#     period = forms.ModelChoiceField(
#         queryset=PeriodMaster.objects.all(), required=False, label="Period"
#     )


class FilterDepartmentCourseForm(forms.Form):
    period = forms.ChoiceField(
        required=False,
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Build choices
        periods = PeriodMaster.objects.all().order_by("-period_start_date")
        period_choices = [("all", "All Periods")] + [
            (str(p.id), str(p.period_name)) for p in periods
        ]
        self.fields["period"].choices = period_choices

        # Set initial = latest period (if not filtering yet)
        if periods.exists() and not self.is_bound:
            self.fields["period"].initial = str(periods.first().id)
