from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from user_management.utils.constants.model_constants import MemberShipChoices


@receiver(user_logged_in)
def set_roles_in_sessions(sender, user, request, **kwargs):
    roles = [role.name for role in user.groups.all()]
    request.session["roles"] = roles
    if len(roles) > 0:
        request.session["current_role"] = (
            MemberShipChoices.FACULTY.value
            if MemberShipChoices.FACULTY.value in roles
            else roles[0]
        )
    else:
        request.session["current_role"] = MemberShipChoices.ANONYMOUS.value


@receiver(user_logged_out)
def remove_roles_from_sessions(sender, user, request, **kwargs):
    if "roles" in request.session:
        del request.session["roles"]
    if "current_role" in request.session:
        del request.session["current_role"]
