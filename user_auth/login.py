# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains login methods.
"""
import werkzeug.exceptions as wz

from user_auth.auth_key import set_auth_key
from user_auth.models import User
from user_auth.password import valid_pw

import data.users as mdb_usr
import common.log as lg


INVALID_LOGIN_MSG = "Your email and password combination is invalid."


def login(email, password):
    """

    Parameters
    ----------
    email: str
    password: str

    Returns
    -------

    """
    if _user_exists(email) and valid_pw(email, password):
        incr_login(email)

        # in this case we separate the auths
        if mdb_usr.are_creds_ok(email, password):
            incr_login(email, True)
        else:  # Note: login will fail other db credentials before getting here
            lg.log_info("!!! Mongo did not recognize a known user (fix!)")
            raise wz.Unauthorized(INVALID_LOGIN_MSG)

        ret = set_auth_key(email)  # musr.get_user_key(email)
        lg.log_debug("Testing that mongo's user key is generated: "
                     + str(mdb_usr.get_user_key(email)))
        return ret
    else:
        raise wz.Unauthorized(INVALID_LOGIN_MSG)


def incr_login(email: str, is_mongo=False):
    if is_mongo:
        mdb_usr.incr_login(email)  # mongo
    else:
        user = User.get(email)
        user.incr_login()


def _user_exists(email: str, is_mongo=False):
    if is_mongo:
        return mdb_usr.user_exists(email)
    else:
        return User.get(email) is not None
