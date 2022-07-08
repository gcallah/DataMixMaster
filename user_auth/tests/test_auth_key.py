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


def test_set_auth_key(tables):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    original_key = user[mdb_usr.KEY]
    set_auth_key(email)
    # sqlite
    user = User.get(email)
    assert isinstance(user.key, str)
    assert user.key != original_key
    assert isinstance(user.issue_time, datetime)
    assert datetime.utcnow() - timedelta(minutes=1) <= user.issue_time
    # new user db
    data_user = mdb_usr.fetch_user(email)
    assert isinstance(data_user[mdb_usr.KEY], str)
    assert data_user[mdb_usr.KEY] != original_key
    assert isinstance(data_user[mdb_usr.ISSUE_TIME], datetime)
    assert datetime.utcnow() - timedelta(minutes=1) <= data_user[mdb_usr.ISSUE_TIME]


def test_valid_key(tables):
    """
    Test that we can see if a User with a given key is in the table.
    """
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    set_auth_key(email)
    user = User.get(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = user.issue_time + AUTH_KEY_TTL - timedelta(
            minutes=1
        )
        valid_key(user.key)
        valid_key(mdb_usr.fetch_user(email)[mdb_usr.KEY])


def test_invalid_key(tables):
    """
    Test that we raise an error if we test that a key is valid and no row
    matches the key.
    """
    with pytest.raises(Unauthorized):
        valid_key("invalid key")


def test_expired_key(tables):
    """
    Test that we raise an error if the user's key has expired.
    """
    # why this is being mocked is unclear - can we do better?
    user = create_test_user()
    email = user[mdb_usr.EMAIL]
    set_auth_key(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = user[mdb_usr.ISSUE_TIME] + AUTH_KEY_TTL + timedelta(
            minutes=1
        )
        with pytest.raises(Unauthorized):
            user = User.get(email)
            valid_key(user.key)
        with pytest.raises(Unauthorized):
            data_user = mdb_usr.fetch_user(email)
            valid_key(data_user[mdb_usr.KEY])
