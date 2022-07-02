# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests login.py
"""
import pytest

import werkzeug.exceptions as wz

import data.users as mdb_usr
import user_auth.tests.helpers as thlp
from user_auth.login import login
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_login_success(tables):
    """
    Test that a successful login returns the user's auth key.
    """
    email = gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    key = login(email, thlp.TEST_PW)
    user = User.get(email)
    assert user.key == key
    assert mdb_usr.get_user_key(email) == key


def test_login_no_user(tables):
    """
    Test that we raise an error when client tries to login a non-existent user.
    """
    email = gen_email()
    with pytest.raises(wz.Unauthorized):
        login(email, 'some password')


def test_login_bad_pw(tables):
    """
    Test that we raise an error when we login a user with a invalid password.
    """
    email = gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    with pytest.raises(wz.Unauthorized):
        login(email, 'wrong password')


def test_incr_num_logins(user, tables):
    """
    Test that when a user logs-in, we increase his login count.
    """
    orig_count = user.num_logins
    login(user.email, thlp.TEST_PW)
    # get the user again so the model is up-to-date
    assert User.get(user.email).num_logins == orig_count + 1
    assert mdb_usr.fetch_user(user.email)[mdb_usr.NUM_LOGINS] == orig_count + 1
