from .models import MenuMaster
from django.db.models import Prefetch
from django.contrib.auth.models import Group
from user_management.utils.constants.model_constants import MemberShipChoices


def user_menus(request):
    if not request.user.is_authenticated:
        return {"menus": []}
    current_role = request.session.get("current_role", None)
    if not current_role or current_role == MemberShipChoices.ANONYMOUS.value:
        return {"menus": []}
    try:
        user_group = Group.objects.get(name=current_role)
    except Group.DoesNotExist:
        return {"menus": []}
    qs = MenuMaster.objects.filter(
        is_enabled=True, parent__isnull=True
    ).prefetch_related(
        Prefetch(
            "children",
            queryset=MenuMaster.objects.filter(
                is_enabled=True, role=user_group
            ).order_by("order"),
        )
    )

    if user_group.name == "Student":
        try:
            student_detail = request.user.student_roll_no_academic_details
            user_program = student_detail.program
        except AttributeError:
            user_program = None
        role_program_qs = (
            qs.filter(role=user_group, program=user_program)
            if user_program
            else qs.none()
        )
        role_only_qs = qs.filter(role=user_group, program__isnull=True)
        menus = role_only_qs | role_program_qs

    else:
        menus = qs.filter(role=user_group)
    return {"menus": menus.distinct().order_by("order")}
