# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests password.py
"""
import pytest
import werkzeug.exceptions as wz

import user_auth.models as mdls
from user_auth.password import (
    valid_pw, create_pw_reset_token, hash_pw, reset_pw
)
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_check_password(tables):
    """
    Tests that we can correctly validate a user's password.
    """
    email = gen_email()
    pw = 'password'
    signup(email=email, pw=pw, fname='first', lname='last')
    valid_pw(email, pw)
    with pytest.raises(wz.Unauthorized):
        valid_pw(email, 'bad password')


def test_req_pw_reset_token(tables, user):
    """
    Tests that we properly create a password reset token.
    """
    token, _ = create_pw_reset_token(user.email)
    user = mdls.User.get(user.email)
    assert hash_pw(user.pw_reset_salt, token) == user.pw_reset_tok


def test_reset_pw(tables, user):
    """
    Tests that we reset a password in the correct circumstances.
    """
    token, _ = create_pw_reset_token(user.email)
    reset_pw(user_id=user.id, token=token, new_pw='new pw')
    user = mdls.User.get(user.email)
    assert user.password == hash_pw(user.salt, 'new pw')


def test_reset_wrong_token(tables, user):
    """
    Tests that we do not reset
    """
    orig_pw = user.password
    token, _ = create_pw_reset_token(user.email)
    reset_pw(user_id=user.id, token="incorrect", new_pw='new pw')
    user = mdls.User.get(user.email)
    assert user.password == orig_pw
