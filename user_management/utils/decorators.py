# utils/decorators.py
from functools import wraps
from django.http import HttpResponseForbidden


def role_required(*roles, strict=False):
    """
    Decorator to ensure the logged-in user has one of the required roles.

    Args:
        *roles: Allowed roles (e.g., "Faculty", "Admin").
        strict (bool): If True, strictly check only `current_role` from session.
                       If False, check against all roles in session.

    Usage:
        @role_required("Faculty", "Admin")
        def my_view(...)

        @role_required("Faculty", strict=True)
        def strict_view(...)
    """

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseForbidden("You must be logged in.")

            if strict:
                # Check only the active/current role
                current_role = request.session.get("current_role")
                if current_role not in roles:
                    return HttpResponseForbidden(
                        "You do not have permission to access this page."
                    )
            else:
                # Check all roles assigned to the user
                session_roles = request.session.get("roles", [])
                if not any(r in roles for r in session_roles):
                    return HttpResponseForbidden(
                        "You do not have permission to access this page."
                    )

            return view_func(request, *args, **kwargs)

        return _wrapped_view

    return decorator
