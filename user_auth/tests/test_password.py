# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
import pytest

from exceptions.exceptions import InvalidPassword
from user_auth.password import valid_pw

from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_check_password(tables):
    """
    Tests that we can correctly validate a user's password.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    valid_pw(email, pw)
    with pytest.raises(InvalidPassword):
        valid_pw(email, 'bad password')
