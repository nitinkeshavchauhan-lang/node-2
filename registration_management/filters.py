import django_filters
from registration_management.models import StudentCourseRegistrationDetail
from django.db.models import Q


class RegisteredCourseFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method="filter_search", label="Search")

    ordering = django_filters.OrderingFilter(
        fields=(
            ("slotbook_entry__course_number__course_number", "course_number"),
            ("slotbook_entry__course_number__course_name", "course_name"),
        ),
        field_labels={
            "slotbook_entry__course_number__course_number": "Course Number",
            "slotbook_entry__course_number__course_name": "Course Name",
        },
        label="Sort by",
    )

    class Meta:
        model = StudentCourseRegistrationDetail
        fields = []

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(slotbook_entry__course_number__course_number__icontains=value)
            | Q(slotbook_entry__course_number__course_name__icontains=value)
        ).distinct()
