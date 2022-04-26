# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid

from common import log
from exceptions.exceptions import Unauthorized
from user_auth.models import User
from user_auth.settings import AUTH_KEY_TTL
import user_auth.utils as utils

import data.users as musr


def set_auth_key(email: str):
    """
    Generates a new API user auth key and saves it to the user.
    """
    key = _gen_auth_key()
    user = User.get(email)
    _add_key_to_user(user, key)
    # Note: mongo version takes in email instead
    _add_key_to_user(email, key, True)
    return key


def _gen_auth_key():
    return str(uuid.uuid4())


def _add_key_to_user(user, key, is_mongo=False):
    if is_mongo:
        musr.update_key(user, key)
        log.log_info("User Key Update: " +
                     str(musr.fetch_user(user).get(musr.KEY, "")) +
                     "\nIssue Time Update: " +
                     str(musr.fetch_user(user).get(musr.ISSUE_TIME, "")))
    else:
        user.key = key
        user.issue_time = utils.now()
        user.save()


def increment_key_use_counter(key):
    user = User.get(key=key)
    mongo_user = musr.fetch_user_by_key(key)
    user.num_logins += 1
    muser_email = mongo_user.get(musr.EMAIL, '')
    if muser_email:
        musr.incr_login(muser_email)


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
    mongo_user_exists = musr.fetch_user_by_key(key) is None
    log.log_info(f"User exists with key {key}: {user_exists}")
    log.log_info(f"MONGOUser exists with key {key}: {mongo_user_exists}")
    return user_exists and mongo_user_exists


def _key_expired(key):
    """
    Returns true iff the key has expired.
    """
    user = User.get(key=key)
    log.log_info(f"""
        Checking if key {key} has expired ...
        {utils.now()=}
        {user.issue_time=}
        {(utils.now() - user.issue_time)=}
        {AUTH_KEY_TTL=}
        {(utils.now() - user.issue_time > AUTH_KEY_TTL)=}
    """)
    mongo_issue_time = utils.now()  # a default value!
    muser = musr.fetch_user_by_key(key)
    if muser:
        mongo_issue_time = muser.get(musr.ISSUE_TIME, "")
    mongo_expired = (utils.now() - mongo_issue_time > AUTH_KEY_TTL)
    log.log_info(f"""
        Checking if MONGOkey {key} has expired ...
        {utils.now()=}
        {mongo_issue_time=}
        {(utils.now() - mongo_issue_time)=}
        {AUTH_KEY_TTL=}
        {(utils.now() - mongo_issue_time > AUTH_KEY_TTL)=}
        {mongo_expired=}
    """)
    return (utils.now() - user.issue_time > AUTH_KEY_TTL) and mongo_expired
