# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid

from exceptions.exceptions import Unauthorized
from user_auth.models import User
from user_auth.settings import AUTH_KEY_TTL
import data.users as mdb_usr
import user_auth.utils as utils


def set_auth_key(email: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    key = _gen_auth_key()
    user = User.get(email)
    user.key = key
    user.issue_time = utils.now()
    user.save()
    mdb_usr.update_key(email, key)
    return key


def _gen_auth_key():
    return str(uuid.uuid4())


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


def _no_user_with_key(key):
    """
    Returns true iff no user with the given key exists.
    """
    x = User.get(key=key) is None
    y = mdb_usr.fetch_user_by_key(key) is None
    return x and y


def _key_expired(key):
    """
    Returns true iff the key has expired.
    """
    muser = mdb_usr.fetch_user_by_key(key)
    mongo_issue_time = muser.get(mdb_usr.ISSUE_TIME)
    mongo_expired = (utils.now() - mongo_issue_time > AUTH_KEY_TTL)
    user = User.get(key=key)
    sqlite_expired = (utils.now() - user.issue_time > AUTH_KEY_TTL)
    return sqlite_expired or mongo_expired
