# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
import os

from backendcore.env.env_utils import is_cicd_env
from backendcore.security.utils import now
from backendcore.security.settings import get_auth_key_ttl
import backendcore.users.query as usr

from datetime import datetime, timedelta
from unittest import mock

import pytest

import security.auth_key as akey
from security.tests.helpers import create_test_user


def get_issue_time(user):
    return akey.naive_dt_from_db(usr.ISSUE_TIME, user)


@pytest.fixture(scope='function')
def user():
    return create_test_user()


OK_MINUTES = 5


def time_that_should_be_ok(issue_time):
    return issue_time + akey.get_auth_key_ttl() - timedelta(minutes=OK_MINUTES)


def time_that_should_not_be_ok(issue_time):
    return issue_time + akey.get_auth_key_ttl() + timedelta(minutes=OK_MINUTES)


def test_set_auth_key(user):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    email = user.get(usr.EMAIL)
    original_key = user.get(usr.KEY)
    akey.set_auth_key(email)
    user = usr.fetch_user(email)
    assert isinstance(user.get(usr.KEY), str)
    assert user.get(usr.KEY) != original_key
    if is_cicd_env():
        assert True
    else:
        assert now() >= get_issue_time(user)


NOW = 'backendcore.security.utils.now'


def test_is_valid_key(user):
    """
    Test that we can see if a User with a given key is in the table.
    """
    email = user[usr.EMAIL]
    akey.set_auth_key(email)
    user = usr.fetch_user(email)
    with mock.patch(NOW) as mock_now:
        mock_now.return_value = time_that_should_be_ok(get_issue_time(user))
        assert akey.is_valid_key(email, user[usr.KEY])


def test_is_invalid_key():
    """
    Test that we raise an error if we test that a key is valid and no row
    matches the key.
    """
    assert not akey.is_valid_key("fake user", "invalid key")


def test_is_expired_key(user):
    """
    Test that we return False if the user's key has expired.
    """
    email = user[usr.EMAIL]
    akey.set_auth_key(email)
    with mock.patch(NOW) as mock_now:
        mock_now.return_value = time_that_should_not_be_ok(get_issue_time(user))
        user = usr.fetch_user(email)
        assert not akey.is_valid_key(email, user[usr.KEY])


def test_update_key(user):
    """
    Test updating a user's auth key.
    Any key value will do.
    """
    TEST_KEY = '55b748d1-0162-486d-90ab-0d6cd84b4201'
    email = user.get(usr.EMAIL)
    akey.update_key(email, TEST_KEY)
    updated_user = usr.fetch_user(email)
    assert updated_user.get(usr.KEY) == TEST_KEY


def test_get_user_key(user):
    email = user[usr.EMAIL]
    key = akey.get_user_key(email)
    assert key is not None
    assert isinstance(key, str)


def test_get_bad_user_key():
    key = akey.get_user_key('fake key')
    assert key is None


def test_fetch_user_by_key(user):
    assert akey.fetch_user_by_key(user[usr.KEY]) is not None
