# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid
from datetime import datetime

from exceptions.exceptions import InvalidAuthKey
from user_auth.models import User
from user_auth.password import validate_pw
from user_auth.settings import AUTH_KEY_TTL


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

    Parameters
    ----------
    key: str

    Raises
    ------
    InvalidAuthKey
    """
    if _no_user_with_key(key) or _key_expired(key):
        raise InvalidAuthKey("Invalid authorization key.")


def _no_user_with_key(key):
    """
    Returns true iff no user with the given key exists.
    """
    return User.get(key=key) is None


def _key_expired(key):
    """
    Returns true iff the key has expired.
    """
    user = User.get(key=key)
    print(now() - user.issue_time)
    return now() - user.issue_time > AUTH_KEY_TTL
