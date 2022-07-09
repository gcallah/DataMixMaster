# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests login.py
"""
import pytest

from user_auth.login import login
from user_auth.models import User
from user_auth.tests.helpers import gen_email, TEST_PW, create_test_user
import data.users as mdb_usr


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
    user = create_test_user()
    assert login(user[mdb_usr.EMAIL], 'wrong password') is None


def test_incr_num_logins(tables):
    """
    Test that when a user logs-in, we increase the user's login count.
    """
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    orig_login_count = mdb_usr.fetch_user(email)[mdb_usr.NUM_LOGINS]
    login(email, TEST_PW)
    assert User.get(email).num_logins == orig_login_count + 1
    assert mdb_usr.fetch_user(email)[mdb_usr.NUM_LOGINS] == orig_login_count + 1
