"""
Authorization key methods.
"""
import uuid

import backendcore.data.db_connect as dbc
import backendcore.common.time_fmts as tfmt
import backendcore.users.query as usr
from backendcore.users.query import (KEY, EMAIL, USER_COLLECT)

from common.api_consts import AUTH

import backendcore.security.utils as utl
from backendcore.security.utils import naive_dt_from_db
from backendcore.security.settings import get_auth_key_ttl


def _gen_auth_key():
    return str(uuid.uuid4())


def get_user_key(user_id: str):
    """
    Return a (string) key this user can use to "stay logged in."
    (Whatever an app decides that means.)
    Return None if bad credentials.
    """
    user = usr.fetch_user(user_id)
    if user:
        return user.get(KEY, None)
    else:
        return None


def update_key(user_id: str, new_key: str):
    """
    Update a user's auth key
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.update_doc(db_nm, USER_COLLECT, {EMAIL: user_id},
                          {KEY: new_key, usr.ISSUE_TIME: tfmt.now()})


def set_auth_key(email: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    key = _gen_auth_key()
    # TODO: the data package should not know how to update the key
    # (e.g. setting the issue date field.) Refactor so that
    # the data package knows nothing about auth.
    update_key(email, key)
    return key


def fetch_user_by_key(key):
    """
    Fetch a user by their authorization key.
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.fetch_one(db_nm, USER_COLLECT,
                         filters={KEY: key})


def exists_user_with_key(key):
    """
    Returns true if user with the given key exists.
    """
    return fetch_user_by_key(key) is not None


def is_key_expired(user_id, key):
    """
    Returns True if the key has expired.
    """
    user = usr.fetch_user(user_id)
    if user:
        issue_dt = naive_dt_from_db(usr.ISSUE_TIME, user)
        return utl.now() - issue_dt >= get_auth_key_ttl()
    else:
        return True


def is_valid_key(user_id: str, auth_key: str):
    """
    Returns whether key is valid.
    Parameters
    ----------
    key: str
    """
    return (get_user_key(user_id) == auth_key and not
            is_key_expired(user_id, auth_key))


def fetch_user_id_by_key(auth_key):
    user = fetch_user_by_key(auth_key)
    if not user:
        return None
    return usr.get_user_id(user)


def is_valid_key_only(auth_key):
    """
    Temporary function until the frontend sends back user_id with login.
    Messy
    """
    user_id = fetch_user_id_by_key(auth_key)
    if not user_id:
        return False
    return not is_key_expired(user_id, auth_key)


def create_auth_key_hdr(auth_key):
    return {AUTH: auth_key}
