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


@pytest.mark.skip("Test was using nonsense assertions to see if login worked!")
def test_login_success(tables):
    """
    This is not at all the correct goal for this test: it should only
    test that a good login logs the user in: the return may be something
    totally different than an auth key!
    Also this test cannot simultaneously be tesging signup!
    Test that a successful login returns the user's auth key.
    """
    pass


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


@pytest.mark.skip('Another rubbish test: we cannot be testing incr logins and '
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
