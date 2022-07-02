# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest
import werkzeug.exceptions as wz

import user_auth.models as mdls
from user_auth.password import (
    valid_pw, create_pw_reset_token, hash_pw, reset_pw
)
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email
from user_auth.settings import PW_RESET_TOK_TTL


def test_check_password(tables):
    """
    Tests that we can correctly validate a user's password.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    assert valid_pw(email, pw)
    assert not valid_pw(email, 'bad password')


def test_valid_password_no_user(tables):
    email = 'no_user_has_this_email@koukoudata.com'
    assert not valid_pw(email, 'some password')


def test_req_pw_reset_token(tables, user):
    """
    Tests that we properly create a password reset token.
    """
    token = create_pw_reset_token(user.email)
    user = mdls.User.get(user.email)
    assert hash_pw(user.pw_reset_salt, token) == user.pw_reset_tok


def test_reset_pw(tables, user):
    """
    Tests that we reset a password in the correct circumstances.
    """
    token = create_pw_reset_token(user.email)
    reset_pw(email=user.email, token=token, new_pw='new pw')
    user = mdls.User.get(user.email)
    assert user.password == hash_pw(user.salt, 'new pw')
    assert user.pw_reset_tok is None
    assert user.pw_reset_salt is None
    assert user.pw_reset_tok_issue_time is None


def test_null_pw_reset_token(tables, user):
    """
    Tests that we reset a password in the correct circumstances.
    """
    assert user.pw_reset_tok is None
    with pytest.raises(wz.Unauthorized):
        reset_pw(email=user.email, token=None, new_pw='new pw')


def test_reset_wrong_token(tables, user):
    """
    Tests that we do not reset
    """
    orig_pw = user.password
    token = create_pw_reset_token(user.email)
    with pytest.raises(wz.Unauthorized):
        reset_pw(email=user.email, token="incorrect", new_pw='new pw')
    user = mdls.User.get(user.email)
    assert user.password == orig_pw


@mock.patch('user_auth.utils.now')
def test_expired_pw_reset_tok(mock_now, tables, user):
    """
    Test that we raise an error if the user's password reset token has expired.
    """
    email = gen_email()
    mock_now.return_value = datetime.utcnow()
    signup(email, 'pw', fname='fn', lname='ln')
    user = mdls.User.get(email)
    tok = create_pw_reset_token(email)
    mock_now.return_value = user.issue_time + PW_RESET_TOK_TTL + timedelta(
        minutes=1
    )
    with pytest.raises(wz.Unauthorized):
        reset_pw(user.email, tok, 'new pw')
