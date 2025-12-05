import base64
import uuid
from collections.abc import Callable
from typing import Any

import requests
from django.http.response import JsonResponse


def assert_and_return(value: Any, expected: Any | Callable[[Any], bool]) -> Any:
    """
    Asserts that the given value matches or satisfies the expected condition,
    including 'in' operator support.

    Args:
        value (Any): The actual value.
        expected (Any or Callable): The expected value, condition function, or container.

    Returns:
        Any: The actual value, if assertion passes.

    Raises:
        AssertionError: If the condition fails.
    """
    if callable(expected):
        assert expected(value)
    elif isinstance(expected, (list, tuple, set, dict, str)):
        assert value in expected
    else:
        assert value == expected
    return value


def xid_to_uuid(xid: str) -> uuid.UUID:
    """
    Convert XID (eXtensible IDentifier) to UUID (Universally Unique Identifier).

    Args:
        xid (str): The XID to be converted.

    Returns:
        uuid.UUID: The converted UUID.

    Note:
        XID is a library for generating globally unique IDs. This function takes an XID
        string, encodes it to UTF-8 bytes, then converts it to a base64 URL-safe string.
        Finally, it converts the base64 string to a UUID and returns it.
    """
    xid_bytes = xid.encode("utf-8")
    base64_str = base64.urlsafe_b64encode(xid_bytes).decode("utf-8")
    return uuid.UUID(base64_str)


def get_ip(request):
    try:
        response = requests.get("https://labs.thejeshgn.com/pub/ip")
        return JsonResponse(response.json())
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
