# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest

from exceptions.exceptions import InvalidPassword, InvalidAuthKey
from user_auth.auth_key import gen_auth_key, valid_key
from user_auth.models import User
from user_auth.settings import AUTH_KEY_TTL
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


@mock.patch('user_auth.auth_key.now')
def test_gen_auth_key(mock_now, tables):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    expected_issue_time = datetime.utcnow()
    mock_now.return_value = expected_issue_time
    email = gen_email()
    signup(email, 'pw', fname='fn', lname='ln')
    key = gen_auth_key(email, 'pw')
    user = User.get(email)
    assert isinstance(key, str)
    assert user.key == key
    assert user.issue_time == expected_issue_time
    assert isinstance(user.issue_time, datetime)


def test_gen_auth_key_invalid_pw(tables):
    """
    Test request to generate a new auth key, but the request has the wrong
    password.
    """
    email = gen_email()
    signup(email, 'pw', fname='fn', lname='ln')
    with pytest.raises(InvalidPassword):
        gen_auth_key(email, 'wrong_pw')


@mock.patch('user_auth.auth_key.now')
def test_valid_key(mock_now, tables):
    """
    Test that we can see if a User with a given key is in the table.
    """
    email = gen_email()
    mock_now.return_value = datetime.utcnow()
    signup(email, 'pw', fname='fn', lname='ln')
    key = gen_auth_key(email, 'pw')
    user = User.get(email)
    mock_now.return_value = user.issue_time + AUTH_KEY_TTL - timedelta(
        minutes=1
    )
    valid_key(key)


def test_invalid_key(tables):
    """
    Test that we raise an error if we test that a key is valid and no row
    matches the key.
    """
    with pytest.raises(InvalidAuthKey):
        valid_key("invalid key")


@mock.patch('user_auth.auth_key.now')
def test_expired_key(mock_now, tables):
    """
    Test that we raise an error if the user's key has expired.
    """
    email = gen_email()
    mock_now.return_value = datetime.utcnow()
    signup(email, 'pw', fname='fn', lname='ln')
    key = gen_auth_key(email, 'pw')
    user = User.get(email)
    mock_now.return_value = user.issue_time + AUTH_KEY_TTL + timedelta(
        minutes=1
    )
    with pytest.raises(InvalidAuthKey):
        valid_key(key)
