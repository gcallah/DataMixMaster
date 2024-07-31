# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest

import backendcore.users.query as usr
from backendcore.security.settings import PW_RESET_TOK_TTL

import security.password as pwd
from security.tests.helpers import (
    gen_email,
    create_test_user,
    TEST_PW,
    temp_user,
)


def test_hash_str_and_salt():
    """
    Tests that we receive a string from the hash_str_and_salt function.
    """
    assert isinstance(pwd.hash_str_and_salt('pswd', 'salt'), str)


def test_hash_str_and_salt_wrong_str():
    """
    Tests that sending something other than a string to hash to the hash_str_and_salt function
    returns a TypeError.
    """
    with pytest.raises(TypeError):
        pwd.hash_str_and_salt(123, 'salt')


def test_hash_str_and_salt_no_str():
    """
    Tests that sending an empty string to the hash_str_and_salt function returns a ValueError
    """
    with pytest.raises(ValueError):
        pwd.hash_str_and_salt('', 'salt')


def test_hash_str_and_salt_wrong_salt():
    """
    Tests that a salt that isn't a string sent to the hash_str_and_salt function
    returns a TypeError.
    """
    with pytest.raises(TypeError):
        pwd.hash_str_and_salt('pswd', 123)


def test_check_password():
    """
    Tests that we can correctly validate a user's password.
    """
    user = create_test_user()
    assert pwd.correct_pw(user[usr.EMAIL], TEST_PW)


def test_correct_password_no_user():
    email = 'no_user_has_this_email@koukoudata.com'
    assert not pwd.correct_pw(email, 'some password')


def test_req_pw_reset_token():
    """
    Tests that we properly create a password reset token.
    """
    user = create_test_user()
    token = pwd.create_pw_reset_token(user[usr.EMAIL])
    user = usr.fetch_user(user[usr.EMAIL])
    assert user[usr.PW_RES_TOK]


def test_reset_pw():
    """
    Tests that we reset a password in the correct circumstances.
    A test like this should never mention salts and so forth!
    """
    user = create_test_user()
    email = user[usr.EMAIL]
    token = pwd.create_pw_reset_token(email)
    pwd.reset_pw(email, token, 'new pw')
    assert pwd.correct_pw(email, 'new pw')


def test_reset_wrong_token(temp_user):
    """
    Tests that we do not change the user's password if the token is
    invalid.
    """
    user = create_test_user()
    orig_pw = user[usr.PASSWD]
    pwd.create_pw_reset_token(user[usr.EMAIL])
    with pytest.raises(ValueError):
        pwd.reset_pw(email=user[usr.EMAIL], token="incorrect", new_pw='new pw')


@pytest.mark.skip('This test is way too complicated.')
def test_expired_pw_reset_tok():
    """
    Test that we raise an error if the user's password reset token has expired.
    """
    user = create_test_user()
    orig_pw = user[usr.PASSWD]
    token = pwd.create_pw_reset_token(user[usr.EMAIL])
    # TODO: The security package should not raise HTTP exceptions.
    with pytest.raises(wz.Unauthorized), mock.patch('backendcore.security.utils.now') as mock_now:
        user = usr.fetch_user(user[usr.EMAIL])
        mock_now.return_value = user[usr.PW_RES_TOK_ISS_TIME] + PW_RESET_TOK_TTL + timedelta(
            minutes=1
        )
        pwd.reset_pw(email=user[usr.EMAIL], token=token, new_pw='new pw')
    assert not pwd.correct_pw(user[usr.EMAIL], 'new pw')
