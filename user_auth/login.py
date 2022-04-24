# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from exceptions.exceptions import Unauthorized
from user_auth.auth_key import set_auth_key
from user_auth.models import User
from user_auth.password import valid_pw, INVALID_LOGIN_MSG

import data.users as usr
import common.log as lg


def login(email, password):
    """

    Parameters
    ----------
    email: str
    password: str

    Returns
    -------

    """
    # mongo email-pw combo validation
    lg.log_debug("Test PW Validation: " +
                 str(usr.are_creds_ok(email, password)))
    _user_exists(email)
    valid_pw(email, password)
    incr_login(email)

    ret = set_auth_key(email)  # usr.get_user_key(email)
    lg.log_debug("Testing that user key is generated: " +
                 str(usr.get_user_key(email)))
    return ret


def incr_login(email: str):
    user = User.get(email)
    user.incr_login()

    before = str(usr.fetch_user(email)[usr.NUM_LOGINS])
    usr.incr_login(email)  # mongo
    lg.log_debug("Testing that login has been incremented:\nbefore="
                 + before + ", after=" +
                 str(usr.fetch_user(email)[usr.NUM_LOGINS]))


def _user_exists(email: str):
    user = User.get(email)
    if not user:
        raise Unauthorized(
            INVALID_LOGIN_MSG
        )
