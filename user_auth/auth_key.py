# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid
from datetime import datetime

from common import log
from exceptions.exceptions import Unauthorized
from user_auth.models import User
from user_auth.settings import AUTH_KEY_TTL


def now() -> datetime:
    """
    Generates "now" in UTC.
    """
    return datetime.utcnow()


def set_auth_key(email: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    key = _gen_auth_key()
    user = User.get(email)
    _add_key_to_user(user, key)
    return key


def _gen_auth_key():
    return str(uuid.uuid4())


def _add_key_to_user(user, key):
    user.key = key
    user.issue_time = now()
    user.save()


def increment_key_use_counter(key):
    user = User.get(key=key)
    user.num_logins += 1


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
        raise Unauthorized("Invalid authorization key.")
    increment_key_use_counter(key)


def _no_user_with_key(key):
    """
    Returns true iff no user with the given key exists.
    """
    user_exists = User.get(key=key) is None
    log.log_info(f"User exists with key {key}: {user_exists}")
    return user_exists


def _key_expired(key):
    """
    Returns true iff the key has expired.
    """
    user = User.get(key=key)
    log.log_info(f"""
        Checking if key {key} has expired ...
        {now()=}
        {user.issue_time=}
        {(now() - user.issue_time)=}
        {AUTH_KEY_TTL=}
        {(now() - user.issue_time > AUTH_KEY_TTL)=}
    """)
    return now() - user.issue_time > AUTH_KEY_TTL
