# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from user_auth.auth_key import set_auth_key
from user_auth.password import correct_pw

import data.users as usr


def login(email, password):
    """

    Parameters
    ----------
    email: str
    password: str

    Returns
    -------

    """
    if correct_pw(email, password):
        incr_login(email)
        ret = set_auth_key(email)
        return ret
    else:
        return None


def incr_login(email: str):
    usr.incr_login(email)
