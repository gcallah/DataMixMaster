# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid

from user_auth.settings import AUTH_KEY_TTL
import data.users as usr
import user_auth.utils as utils


def set_auth_key(email: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    key = _gen_auth_key()
    # TODO: the data package should not know how to update the key
    # (e.g. setting the issue date field.) Refactor so that
    # the data package knows nothing about auth.
    usr.update_key(email, key)
    return key


def _gen_auth_key():
    return str(uuid.uuid4())


def is_valid_key(key):
    """
    Returns whether key is valid.

    Parameters
    ----------
    key: str

    """
    return (exists_user_with_key(key) and key_not_expired(key))


def exists_user_with_key(key):
    """
    Returns true if user with the given key exists.
    """
    return usr.fetch_user_by_key(key) is not None


def key_not_expired(key):
    """
    Returns true if the key has not expired.
    """
    user = usr.fetch_user_by_key(key)
    issue_time = user.get(usr.ISSUE_TIME)
    return utils.now() - issue_time <= AUTH_KEY_TTL
