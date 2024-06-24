"""
Authorization key methods.
"""
import uuid

import user_data.users as usr

from security.settings import AUTH_KEY_TTL
import security.utils as utl
from security.utils import naive_dt_from_db

AUTH = 'Authorization'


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


def is_valid_key(key: str):
    """
    Returns whether key is valid.
    Parameters
    ----------
    key: str
    """
    return (exists_user_with_key(key) and not is_key_expired(key))


def exists_user_with_key(key):
    """
    Returns true if user with the given key exists.
    """
    return usr.fetch_user_by_key(key) is not None


def is_key_expired(key):
    """
    Returns True if the key has expired.
    """
    user = usr.fetch_user_by_key(key)
    if user:
        issue_dt = naive_dt_from_db(usr.ISSUE_TIME, user)
        return utl.now() - issue_dt >= AUTH_KEY_TTL
    else:
        return True
