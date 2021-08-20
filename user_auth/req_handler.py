# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
The interface for the user_auth package.
"""
from exceptions.exceptions import Unauthorized
from user_auth.auth_key import valid_key
from user_auth.login import login
from user_auth.signup import signup

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'
ORG = 'org'

AUTH_KEY = 'Auth-Key'


def signup_req(args: dict):
    """
    Signs up a user. Returns authorization key.
    """
    auth_key = signup(
        args[EMAIL],
        args[PASSWORD],
        args[FIRST_NAME],
        args[LAST_NAME],
        args.get(ORG)
    )
    return {
        AUTH_KEY: auth_key
    }


def login_req(args: dict):
    """
    Logins in a user. Returns authorization key.
    """
    auth_key = login(
        args[EMAIL], args[PASSWORD]
    )
    return {
        AUTH_KEY: auth_key
    }


def valid_key_req(headers: dict):
    """
    Validates an authorization key. Raises "Unauthorized" exception if
    the key is missing or invalid.
    """
    if AUTH_KEY not in headers:
        raise Unauthorized("No authentication key provided.")
    valid_key(headers[AUTH_KEY])
