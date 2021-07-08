# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests login.py
"""
import pytest

import werkzeug.exceptions as wz
from exceptions.exceptions import NoSuchUser
from user_auth.login import login
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_login_success(tables):
    """
    Test that a successful login returns the user's auth key.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    key = login(email, pw)
    user = User.get(email)
    assert user.key == key


def test_login_no_user(tables):
    """
    Test that we raise an error when client tries to login a non-existent user.
    """
    email = gen_email()
    with pytest.raises(NoSuchUser):
        login(email, 'some password')


def test_login_bad_pw(tables):
    """
    Test that we raise an error when we login a user with a invalid password.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    with pytest.raises(wz.Unauthorized):
        login(email, 'wrong password')
