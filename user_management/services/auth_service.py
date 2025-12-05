from django.conf import settings
from django.contrib.auth import authenticate
from django.contrib.auth import login

from study_on_campus.utils.common_types import ErrorType
from user_management.utils.constants import AuthResponseMessage
from user_management.utils.types import UserType


class AuthService:
    """
    A service class responsible for handling user authentication.

    Methods:
        authenticate_user(request: dict, user_data: dict) -> tuple[UserType, ErrorType]:
            Authenticates a user based on the provided credentials and request.
    """

    @staticmethod
    def authenticate_user(request: dict, user_data: dict) -> tuple[UserType, ErrorType]:
        """
        Authenticates a user by validating the provided credentials and logs the user in.

        Args:
            request (dict): The HTTP request object containing session and user data.
            user_data (dict): A dictionary containing the user's login credentials with keys "username" and "password".

        Returns:
            tuple: A tuple containing the user object if authentication is successful, and None.
                   If authentication fails, None and an error message are returned.
        """
        try:
            user = authenticate(
                request,
                username=user_data["username"],
                password=user_data["password"],
            )
            if user is None:
                return None, AuthResponseMessage.INVALID_CREDENTIALS.value
            login(request, user, backend=settings.LDAP_AUTH_BACKEND)
            return user, None
        except Exception as e:
            return None, str(e)
