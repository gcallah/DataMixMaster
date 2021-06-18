# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid
from datetime import datetime

from exceptions.exceptions import InvalidAuthKey
from user_auth.models import User
from user_auth.password import validate_pw


def now() -> datetime:
    """
    Generates "now" in UTC.
    """
    return datetime.utcnow()


def gen_auth_key(email: str, password: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    user = User.get(email)
    validate_pw(user, password)
    key = _gen_auth_key()
    _add_key_to_user(user, key)
    return key


def _gen_auth_key():
    return str(uuid.uuid4())


def _add_key_to_user(user, key):
    user.key = key
    user.issue_time = now()
    user.save()


def valid_key(key):
    """
    Raises error if provided auth key is invalid.
    """
    if User.get(key=key) is None:
        raise InvalidAuthKey("Invalid authorization key.")
