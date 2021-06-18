# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
import pytest

from exceptions.exceptions import InvalidPassword
from user_auth.password import validate_pw

from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_check_password(tables):
    """
    Tests that we can correctly validate a user's password.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    user = User.get(email)
    validate_pw(user, pw)
    with pytest.raises(InvalidPassword):
        validate_pw(user, 'bad password')
