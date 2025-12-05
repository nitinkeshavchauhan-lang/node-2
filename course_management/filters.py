import django_filters
from django.db.models import Q
from slotbook_management.models.slot_book_models import SlotBookEntry


class DepartmentCourseFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method="filter_search", label="Search")

    ordering = django_filters.OrderingFilter(
        # map friendly names (used in ?ordering=<name>) -> actual model fields
        fields=(
            ("course_number__course_number", "course_number"),
            ("course_number__course_name", "course_name"),
        ),
        field_labels={
            "course_number__course_number": "Course Number",
            "course_number__course_name": "Course Name",
        },
        label="Sort by",
    )

    class Meta:
        model = SlotBookEntry
        fields = []

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(course_number__course_number__icontains=value)
            | Q(course_number__course_name__icontains=value)
            | Q(course_number__course_type__type_name__icontains=value)
            | Q(course_number__ctf_course_category__category_name__icontains=value)
            | Q(faculty__user__first_name__icontains=value)
            | Q(faculty__user__last_name__icontains=value)
        ).distinct()
