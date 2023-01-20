# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
The interface for the user_auth package.
This should go away!
"""
import user_auth.login as lgn
import user_auth.signup as sgn

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'
ORG = 'org'
PW_RESET_TOK = 'pw_reset_token'
USER_ID = 'id'
NEW_PW = 'new_password'

AUTH_KEY = 'Auth-Key'


def signup(args: dict) -> dict:
    """
    Signs up a user. Returns authorization key.
    """
    auth_key = sgn.signup(
        args[EMAIL],
        args[PASSWORD],
        args[FIRST_NAME],
        args[LAST_NAME],
        args.get(ORG)
    )
    return {
        AUTH_KEY: auth_key
    }


def login(args: dict) -> dict:
    """
    Logins in a user. Returns authorization key.
    """
    auth_key = lgn.login(
        args[EMAIL], args[PASSWORD]
    )
    if not auth_key:
        return None
    return {
        AUTH_KEY: auth_key
    }
