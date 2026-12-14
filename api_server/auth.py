"""
Auth checks shared by our endpoints.

Built on backendcore's helpers, so every protected route answers the same
way: 401 when the caller's auth key is missing or unknown, 403 when the key
is known but not permitted. Error messages never echo the key back.
"""
from functools import wraps

from flask import request
import werkzeug.exceptions as wz

import backendcore.api.common as acmn
import backendcore.security.auth_key as ak

INVALID_KEY = 'Missing or invalid auth key.'


def requires(protocol: str, action: str):
    """
    Decorator for a Resource method: the request's auth key must belong to
    a known user (else 401) whom security protocol `protocol` permits to do
    `action` (else 403). The user comes from the auth key alone, never from
    the request body.
    """
    def decorator(method):
        @wraps(method)
        def wrapper(*args, **kwargs):
            user_id, auth_key = acmn.require_caller(request)
            acmn.check_permitted(protocol, action, user_id, auth_key)
            return method(*args, **kwargs)
        return wrapper
    return decorator


def require_key_for(user_id: str) -> None:
    """
    Raise Unauthorized (401) unless the request's auth key is a valid key
    for `user_id`.
    """
    auth_key = acmn.get_auth_key_from_request(request)
    if not ak.is_valid_key(user_id, auth_key):
        raise wz.Unauthorized(INVALID_KEY)
