import logging

from django.contrib import messages
from django.shortcuts import redirect
from django.shortcuts import render
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from study_on_campus.utils.common_constants import CoreResponseMessage
from user_management.forms.login_form import LoginForm
from user_management.services import AuthService
from user_management.utils.constants import AuthResponseMessage

logger = logging.getLogger("user_management")


def login(request):
    """
    Handle user login via POST and render login form on GET.

    On POST:
        - Validates login form input.
        - Attempts to authenticate user using AuthService.
        - Logs success or failure events.
        - Displays relevant messages and redirects based on authentication result.

    On GET:
        - Renders the login page with a blank form.

    Args:
        request (HttpRequest): The HTTP request object containing method and user input.

    Returns:
        HttpResponse: Renders login page or redirects to home based on authentication outcome.
    """
    if request.method == "POST":
        login_form = LoginForm(request.POST)

        if not login_form.is_valid():
            logger.warning("Login form invalid: %s", login_form.errors)
            return render(request, "users/login.html", {"form": login_form})

        _, error = AuthService.authenticate_user(request, login_form.cleaned_data)
        if error:
            logger.info(
                "Authentication failed for username: %s - Reason: %s",
                login_form.cleaned_data.get("username"),
                error,
            )
            messages.error(
                request,
                CoreResponseMessage.ERROR_PROCESSING_REQUEST.value
                if error != AuthResponseMessage.INVALID_CREDENTIALS.value
                else error,
            )
            return render(request, "users/login.html", {"form": login_form})

        messages.success(request, AuthResponseMessage.AUTHENTICATION_SUCCESSFUL.value)
        return redirect("home")

    return render(request, "users/login.html", {"form": LoginForm()})


@login_required
def switch_role(request):
    if request.method == "POST":
        selected_role = request.POST.get("role")
        role_object = Group.objects.filter(name=selected_role).first()
        if role_object and role_object in request.user.groups.all():
            request.session["current_role"] = selected_role
            messages.success(request, f"Switched to role: {selected_role}")
            return redirect("home")

        messages.error(request, "You cannot switch to this role.")
        return redirect("home")

    # Fallback for GET or invalid requests
    messages.error(request, "Invalid request method.")
    return redirect("home")
