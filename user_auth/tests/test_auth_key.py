# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest

from exceptions.exceptions import Unauthorized
from user_auth.auth_key import set_auth_key, valid_key
from user_auth.models import User
from user_auth.settings import AUTH_KEY_TTL
from user_auth.signup import signup
from user_auth.tests.helpers import create_test_user
import data.users as mdb_usr


@mock.patch('user_auth.utils.now')
def test_gen_auth_key(mock_now, tables):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    expected_issue_time = datetime.utcnow()
    mock_now.return_value = expected_issue_time
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    key = set_auth_key(email)
    user = User.get(email)
    assert isinstance(key, str)
    assert user.key == key
    assert user.issue_time == expected_issue_time
    assert isinstance(user.issue_time, datetime)


@mock.patch('user_auth.utils.now')
def test_valid_key(mock_now, tables):
    """
    Test that we can see if a User with a given key is in the table.
    """
    mock_now.return_value = datetime.utcnow()
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    key = set_auth_key(email)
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
    with pytest.raises(Unauthorized):
        valid_key("invalid key")


@mock.patch('user_auth.utils.now')
def test_expired_key(mock_now, tables):
    """
    Test that we raise an error if the user's key has expired.
    """
    # why this is being mocked is unclear - can we do better?
    mock_now.return_value = datetime.utcnow()
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    key = set_auth_key(email)
    user = User.get(email)
    mock_now.return_value = user.issue_time + AUTH_KEY_TTL + timedelta(
        minutes=1
    )
    with pytest.raises(Unauthorized):
        valid_key(key)
