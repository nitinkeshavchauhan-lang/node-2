import pytest
from django.contrib.messages import get_messages
from django.urls import reverse

from study_on_campus.utils.common_classes import TestCase
from study_on_campus.utils.common_constants import CoreResponseMessage
from study_on_campus.utils.common_functions import assert_and_return
from user_management.utils.constants import AuthResponseMessage

test_cases = [
    TestCase(
        name="Success: Valid Credentials Login",
        test_type="success",
        mock_data={"username": "testuser", "password": "securepassword"},
        expected_result=AuthResponseMessage.AUTHENTICATION_SUCCESSFUL.value,
        assert_test=lambda response, expected_message: (
            assert_and_return(response.status_code, 200),
            assert_and_return(
                expected_message,
                [m.message for m in get_messages(response.wsgi_request)],
            ),
        ),
    ),
    TestCase(
        name="Failure: Invalid Credentials Login",
        test_type="invalid_credentials",
        mock_data={"username": "wronguser", "password": "wrongpass"},
        expected_result=AuthResponseMessage.INVALID_CREDENTIALS.value,
        assert_test=lambda response, expected_message: (
            assert_and_return(response.status_code, 200),
            assert_and_return("users/login.html", [t.name for t in response.templates]),
            assert_and_return(
                expected_message,
                [m.message for m in get_messages(response.wsgi_request)],
            ),
        ),
    ),
    TestCase(
        name="Failure: Server Error during Login",
        test_type="server_error",
        mock_data={"username": "testuser", "password": "securepassword"},
        expected_result=CoreResponseMessage.ERROR_PROCESSING_REQUEST.value,
        assert_test=lambda response, expected_message: (
            assert_and_return(response.status_code, 200),
            assert_and_return(
                expected_message,
                [m.message for m in get_messages(response.wsgi_request)],
            ),
            assert_and_return("users/login.html", [t.name for t in response.templates]),
        ),
    ),
    TestCase(
        name="GET: Render Login Page",
        test_type="get",
        mock_data=None,
        expected_result=None,
        assert_test=lambda response, _: (
            assert_and_return(response.status_code, 200),
            assert_and_return("users/login.html", [t.name for t in response.templates]),
        ),
    ),
]


@pytest.mark.parametrize("test_case", test_cases, ids=[tc.name for tc in test_cases])
@pytest.mark.django_db
def test_login_view(client, mocker, test_case):
    if test_case.test_type == "success":
        mock_user = mocker.Mock(username="testuser")
        mocker.patch(
            "user_management.services.auth_service.AuthService.authenticate_user",
            return_value=(mock_user, None),
        )
        response = client.post(
            reverse("login_user"), data=test_case.mock_data, follow=True
        )
        test_case.assert_test(response, test_case.expected_result)

    elif test_case.test_type == "invalid_credentials":
        mocker.patch(
            "user_management.services.auth_service.AuthService.authenticate_user",
            return_value=(None, AuthResponseMessage.INVALID_CREDENTIALS.value),
        )
        response = client.post(
            reverse("login_user"), data=test_case.mock_data, follow=True
        )
        test_case.assert_test(response, test_case.expected_result)

    elif test_case.test_type == "server_error":
        mocker.patch(
            "user_management.services.auth_service.AuthService.authenticate_user",
            return_value=(None, "Unexpected error"),
        )
        response = client.post(
            reverse("login_user"), data=test_case.mock_data, follow=True
        )
        test_case.assert_test(response, test_case.expected_result)

    elif test_case.test_type == "get":
        response = client.get(reverse("login_user"))
        test_case.assert_test(response, test_case.expected_result)
