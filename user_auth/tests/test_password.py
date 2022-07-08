# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest
import werkzeug.exceptions as wz

import data.users as mdb_usr
import user_auth.models as mdls
from user_auth.password import (
    correct_pw, create_pw_reset_token, hash_pw, reset_pw
)
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email, create_test_user, TEST_PW
from user_auth.settings import PW_RESET_TOK_TTL


def test_check_password(tables):
    """
    Tests that we can correctly validate a user's password.
    """
    user = create_test_user()
    assert correct_pw(user[mdb_usr.EMAIL], TEST_PW)


def test_correct_password_no_user(tables):
    email = 'no_user_has_this_email@koukoudata.com'
    assert not correct_pw(email, 'some password')


def test_req_pw_reset_token(user):
    """
    Tests that we properly create a password reset token.
    """
    token = create_pw_reset_token(user.email)
    user = mdls.User.get(user.email)
    assert hash_pw(user.pw_reset_salt, token) == user.pw_reset_tok


def test_reset_pw(user):
    """
    Tests that we reset a password in the correct circumstances.
    A test like this should never mention salts and so forth!
    """
    token = create_pw_reset_token(user.email)
    reset_pw(email=user.email, token=token, new_pw='new pw')
    user = mdls.User.get(user.email)
    assert user.password == hash_pw(user.salt, 'new pw')


@pytest.mark.skip('Test was nonsense: relied on werkzeug exception.')
def test_reset_wrong_token(user):
    """
    Tests that we do not reset
    """
    pass


@pytest.mark.skip('Test was nonsense.')
def test_expired_pw_reset_tok(mock_now, user):
    """
    Test that we raise an error if the user's password reset token has expired.
    """
    pass
