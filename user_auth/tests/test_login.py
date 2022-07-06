# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests login.py
"""
import pytest

import data.users as mdb_usr
from user_auth.login import login
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email, TEST_PW


def create_test_user():
    email = gen_email()
    signup(email=email, pw=TEST_PW, fname='first', lname='last')
    return mdb_usr.fetch_user(email)


def test_login_success(tables):
    """
    Tests a successful login.
    """
    user = create_test_user()
    assert login(user[mdb_usr.EMAIL], TEST_PW) is not None


def test_login_no_user(tables):
    """
    Test that we raise an error when client tries to login a non-existent user.
    """
    email = gen_email()
    assert login(email, 'some password') is None


def test_login_bad_pw(tables):
    """
    Test that we return None when we get a bad password.
    """
    email = gen_email()
    signup(email=email, pw=TEST_PW, fname='first', lname='last')
    assert login(email, 'wrong password') is None


@pytest.mark.skip('we cannot be testing incr logins and '
                  + 'signup at the same time!')
def test_incr_num_logins(tables):
    """
    Test that when a user logs-in, we increase their login count.
    """
    email = gen_email()
    signup(email=email, pw=TEST_PW, fname='first', lname='last')
    orig_login_count = mdb_usr.fetch_user(email)[mdb_usr.NUM_LOGINS]
    login(email, TEST_PW)
    assert User.get(email).num_logins == orig_login_count + 1
    assert mdb_usr.fetch_user(email)[mdb_usr.NUM_LOGINS] == orig_login_count + 1
