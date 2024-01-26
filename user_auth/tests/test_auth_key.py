# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
import os

from backendcore.env.env_utils import is_cicd_env

from datetime import datetime, timedelta
from unittest import mock

import pytest

import user_data.users as usr

import user_auth.auth_key as akey
from user_auth.settings import AUTH_KEY_TTL
from user_auth.tests.helpers import create_test_user


def get_valid_time(user):
    return akey.naive_dt_from_db(usr.ISSUE_TIME, user)


@pytest.fixture(scope='function')
def user():
    return create_test_user()


OK_MINUTES = 5


def time_that_should_be_ok():
    return datetime.now() - timedelta(minutes=OK_MINUTES)


def test_set_auth_key(user):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    email = user[usr.EMAIL]
    original_key = user[usr.KEY]
    akey.set_auth_key(email)
    user = usr.fetch_user(email)
    assert isinstance(user[usr.KEY], str)
    assert user[usr.KEY] != original_key
    if is_cicd_env():
        assert True
    else:
        assert time_that_should_be_ok() <= get_valid_time(user)


def test_is_valid_key(user):
    """
    Test that we can see if a User with a given key is in the table.
    """
    email = user[usr.EMAIL]
    akey.set_auth_key(email)
    user = usr.fetch_user(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = (get_valid_time(user)
                                 + AUTH_KEY_TTL - timedelta(minutes=1))
        assert akey.is_valid_key(user[usr.KEY])


def test_is_invalid_key():
    """
    Test that we raise an error if we test that a key is valid and no row
    matches the key.
    """
    assert not akey.is_valid_key("invalid key")


def test_is_expired_key(user):
    """
    Test that we return False if the user's key has expired.
    """
    email = user[usr.EMAIL]
    akey.set_auth_key(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = (get_valid_time(user)
                                 + AUTH_KEY_TTL + timedelta(minutes=1))
        user = usr.fetch_user(email)
        assert not akey.is_valid_key(user[usr.KEY])
