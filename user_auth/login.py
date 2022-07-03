# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from user_auth.auth_key import set_auth_key
from user_auth.models import User
from user_auth.password import correct_pw

import data.users as mdb_usr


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
    mdb_usr.incr_login(email)
    user = User.get(email)
    user.incr_login()
