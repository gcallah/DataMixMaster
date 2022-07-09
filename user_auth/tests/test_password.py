# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest
import werkzeug.exceptions as wz

import data.users as mdb_usr
from user_auth.password import (
    correct_pw, create_pw_reset_token, hash_pw, reset_pw
)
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


def test_req_pw_reset_token(tables):
    """
    Tests that we properly create a password reset token.
    """
    # TODO: This test could be simplified. How about merely asserting that
    # the relevant fields were set?
    user = create_test_user()
    token = create_pw_reset_token(user[mdb_usr.EMAIL])
    user = mdb_usr.fetch_user(user[mdb_usr.EMAIL])
    hashed_tok = hash_pw(user[mdb_usr.PW_RES_SALT], token)
    assert hashed_tok == user[mdb_usr.PW_RES_TOK]


def test_reset_pw():
    """
    Tests that we reset a password in the correct circumstances.
    A test like this should never mention salts and so forth!
    """
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    token = create_pw_reset_token(email)
    reset_pw(email, token, 'new pw')
    assert correct_pw(email, 'new pw')


def test_reset_wrong_token(user):
    """
    Tests that we do not change the user's password if the token is
    invalid.
    """
    orig_pw = user.password
    create_pw_reset_token(user.email)
    # TODO: The user_auth package should not raise HTTP exceptions.
    with pytest.raises(wz.Unauthorized):
        reset_pw(email=user.email, token="incorrect", new_pw='new pw')
    assert not correct_pw(user.email, 'new pw')


def test_expired_pw_reset_tok(tables):
    """
    Test that we raise an error if the user's password reset token has expired.
    """
    user = create_test_user()
    orig_pw = user[mdb_usr.PASSWD]
    token = create_pw_reset_token(user[mdb_usr.EMAIL])
    # TODO: The user_auth package should not raise HTTP exceptions.
    with pytest.raises(wz.Unauthorized), mock.patch('user_auth.utils.now') as mock_now:
        user = mdb_usr.fetch_user(user[mdb_usr.EMAIL])
        mock_now.return_value = user[mdb_usr.PW_RES_TOK_ISS_TIME] + PW_RESET_TOK_TTL + timedelta(
            minutes=1
        )
        reset_pw(email=user[mdb_usr.EMAIL], token=token, new_pw='new pw')
    assert not correct_pw(user[mdb_usr.EMAIL], 'new pw')
