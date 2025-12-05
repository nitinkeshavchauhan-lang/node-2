from enum import Enum


class AuthResponseMessage(Enum):
    AUTHENTICATION_SUCCESSFUL = "Logged in successfully"
    INVALID_CREDENTIALS = "Invalid credentials"
