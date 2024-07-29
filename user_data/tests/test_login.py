# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests login.py
"""
import pytest

import backendcore.common.time_fmts as tfmt
import backendcore.users.query as usr

from user_data.login import login

from security.tests.helpers import gen_email, TEST_PW, create_test_user


def test_login_success():
    """
    Tests a successful login.
    """
    user = create_test_user()
    assert login(user[usr.EMAIL], TEST_PW) is not None
    usr.del_user(user[usr.EMAIL])  # cleanup!


def test_login_no_user():
    """
    Test that we raise an error when client tries to login a non-existent user.
    """
    email = gen_email()
    assert login(email, 'some password') is None


def test_login_bad_pw():
    """
    Test that we return None when we get a bad password.
    """
    user = create_test_user()
    assert login(user[usr.EMAIL], 'wrong password') is None
    usr.del_user(user[usr.EMAIL])  # cleanup!


def test_record_login():
    """
    Test that when a user logs-in, we record the date.
    """
    user = create_test_user()
    email = user[usr.EMAIL]
    today = tfmt.get_today()
    login(email, TEST_PW)
    user = usr.fetch_user(email)
    assert today in user[usr.LOGINS]
    usr.del_user(email)  # cleanup!
