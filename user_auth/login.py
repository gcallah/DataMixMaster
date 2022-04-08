# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from exceptions.exceptions import Unauthorized
from user_auth.auth_key import set_auth_key
from user_auth.models import User
from user_auth.password import valid_pw, INVALID_LOGIN_MSG
# import data.users as usr


def login(email, password):
    """

    Parameters
    ----------
    email: str
    password: str

    Returns
    -------

    """

    _user_exists(email)
    valid_pw(email, password)
    incr_login(email)
    return set_auth_key(email)
    # if usr.are_creds_ok(email, password):
    #     usr.incr_login(email)
    #     return usr.get_user_key(email)
    # return None


def incr_login(email: str):
    user = User.get(email)
    user.incr_login()


def _user_exists(email: str):
    user = User.get(email)
    if not user:
        raise Unauthorized(
            INVALID_LOGIN_MSG
        )
