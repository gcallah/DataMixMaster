# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Contains methods for parsing HTTP requests and returning responses.
"""
from flask import Request

from user_auth.login import login
from user_auth.signup import signup

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'

AUTH_KEY = 'auth_key'


def signup_req(request: Request):
    """
    Processes a signup request.
    """
    args = request.json
    auth_key = signup(
        args[EMAIL], args[PASSWORD], args[FIRST_NAME], args[LAST_NAME]
    )
    return {
        AUTH_KEY: auth_key
    }


def login_req(request: Request):
    """
    Process a login request.
    """
    args = request.json
    auth_key = login(
        args[EMAIL], args[PASSWORD]
    )
    return {
        AUTH_KEY: auth_key
    }
