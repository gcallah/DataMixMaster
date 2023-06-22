# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
from user_auth.auth_key import set_auth_key
from user_auth.password import correct_pw

import user_data.users as usr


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
        ret = set_auth_key(email)
        usr.add_login(email)
        return ret
    else:
        return None
