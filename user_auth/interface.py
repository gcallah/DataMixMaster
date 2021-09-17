# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
The interface for the user_auth package.
"""
import user_auth.auth_key as ak
import user_auth.login as lgn
import user_auth.signup as sgn
import user_auth.password as pw

from exceptions.exceptions import Unauthorized

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'
ORG = 'org'
PW_RESET_TOK = 'pw_reset_tok'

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
    return {
        AUTH_KEY: auth_key
    }


def valid_key(headers: dict):
    """
    Validates an authorization key. Raises "Unauthorized" exception if
    the key is missing or invalid.
    """
    if AUTH_KEY not in headers:
        raise Unauthorized("No authentication key provided.")
    ak.valid_key(headers[AUTH_KEY])


def req_pw_reset(args: dict) -> dict:
    """
    Generates and returns new password reset token.
    """
    return {
        PW_RESET_TOK: pw.create_pw_reset_token(args[EMAIL])
    }
