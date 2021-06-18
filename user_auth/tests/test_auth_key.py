# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
import pytest

from exceptions.exceptions import InvalidPassword
from user_auth.auth_key import gen_auth_key
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_gen_auth_key(tables):
    email = gen_email()
    signup(email, 'pw', fname='fn', lname='ln')
    key = gen_auth_key(email, 'pw')
    user = User.get(email)
    assert isinstance(key, str)
    assert user.key == key


def test_gen_auth_key_invalid_pw(tables):
    """
    Test request to generate a new auth key, but the request has the wrong
    password.
    """
    email = gen_email()
    signup(email, 'pw', fname='fn', lname='ln')
    with pytest.raises(InvalidPassword):
        gen_auth_key(email, 'wrong_pw')
