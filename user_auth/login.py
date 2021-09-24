# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from exceptions.exceptions import Unauthorized
from user_auth.auth_key import set_auth_key
from user_auth.models import User
from user_auth.password import valid_pw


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


def incr_login(email: str):
    user = User.get(email)
    user.incr_login()


def _user_exists(email: str):
    user = User.get(email)
    if not user:
        raise Unauthorized(
            "Your email and password combination is invalid."
        )
