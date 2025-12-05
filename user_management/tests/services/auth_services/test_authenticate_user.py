import pytest

from study_on_campus.utils.common_classes import TestCase
from study_on_campus.utils.common_functions import assert_and_return
from user_management.services.auth_service import AuthService
from user_management.tests.mocks.user_mock import UserFactory
from user_management.utils.constants import AuthResponseMessage

test_cases = [
    TestCase(
        name="Success: Authenticating Users Successfully",
        test_type="success",
        mock_data={"username": "testuser", "password": "securepassword"},
        expected_result=("testuser", None),
        assert_test=(
            lambda result, expected_result: (
                pytest.fail(result[1]) if result[1] else None,
                assert_and_return(result[0].username, expected_result[0]),
            )
        ),
    ),
    TestCase(
        name="Failure: Invalid Credentials",
        test_type="failure_invalid_credentials",
        mock_data={"username": "wronguser", "password": "wrongpassword"},
        expected_result=(None, AuthResponseMessage.INVALID_CREDENTIALS.value),
        assert_test=(
            lambda result, expected_result: (
                pytest.fail(result[1]) if not result[1] else None,
                assert_and_return(result[0], expected_result[0]),
                assert_and_return(result[1], expected_result[1]),
            )
        ),
    ),
    TestCase(
        name="Failure: LDAP Server Error during Login",
        test_type="failure_ldap_server_error",
        mock_data={"username": "testuser", "password": "securepassword"},
        expected_result=(None, "Exception"),
        assert_test=(
            lambda result, expected_result: (
                print(f"[FAILURE - SERVER] Result: {result}"),
                pytest.fail(result[1]) if not result[1] else None,
                assert_and_return(result[0], expected_result[0]),
                assert_and_return(result[1], expected_result[1]),
            )
        ),
    ),
]


@pytest.mark.parametrize("test_case", test_cases, ids=[tc.name for tc in test_cases])
def test_authenticate_user(test_case, mocker, transactional_db):
    _ = transactional_db
    mock_user = UserFactory.create(username="testuser", password="securepassword")
    request = mocker.MagicMock()
    request.POST.get.side_effect = lambda key: test_case.mock_data.get(key)
    if test_case.test_type == "success":
        mocker.patch(
            "user_management.services.auth_service.authenticate", return_value=mock_user
        )
        mocker.patch(
            "user_management.services.auth_service.login", return_value=mock_user
        )
    elif test_case.test_type == "failure_invalid_credentials":
        mocker.patch(
            "user_management.services.auth_service.authenticate", return_value=None
        )
    else:
        mocker.patch(
            "user_management.services.auth_service.authenticate", return_value=mock_user
        )
        mocker.patch(
            "user_management.services.auth_service.login",
            side_effect=Exception("Exception"),
        )

    result = AuthService.authenticate_user(request, test_case.mock_data)
    test_case.assert_test(result, test_case.expected_result)
