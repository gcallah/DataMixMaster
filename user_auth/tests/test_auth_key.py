# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests auth_key.py
"""
from datetime import datetime, timedelta
from unittest import mock

import pytest

from exceptions.exceptions import Unauthorized
from user_auth.auth_key import set_auth_key, valid_key
from user_auth.settings import AUTH_KEY_TTL
from user_auth.tests.helpers import create_test_user
import data.users as usr


# TODO: Remove "tables" when create_test_user
# doesn't rely on sqlite any longer.
def test_set_auth_key(tables):
    """
    Test our auth key generation adds the key and issue time fields to the
    user.
    """
    user = create_test_user()
    email = user[usr.EMAIL]
    original_key = user[usr.KEY]
    set_auth_key(email)
    user = usr.fetch_user(email)
    assert isinstance(user[usr.KEY], str)
    assert user[usr.KEY] != original_key
    assert isinstance(user[usr.ISSUE_TIME], datetime)
    assert datetime.utcnow() - timedelta(minutes=1) <= user[usr.ISSUE_TIME]


# TODO: Remove "tables" when create_test_user
# doesn't rely on sqlite any longer.
def test_valid_key(tables):
    """
    Test that we can see if a User with a given key is in the table.
    """
    user = create_test_user()
    email = user[usr.EMAIL]
    set_auth_key(email)
    user = usr.fetch_user(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = user[usr.ISSUE_TIME] + AUTH_KEY_TTL - timedelta(
            minutes=1
        )
        valid_key(user[usr.KEY])


# TODO: Remove "tables" when create_test_user
# doesn't rely on sqlite any longer.
def test_invalid_key(tables):
    """
    Test that we raise an error if we test that a key is valid and no row
    matches the key.
    """
    with pytest.raises(Unauthorized):
        valid_key("invalid key")


# TODO: Remove "tables" when create_test_user
# doesn't rely on sqlite any longer.
def test_expired_key(tables):
    """
    Test that we raise an error if the user's key has expired.
    """
    user = create_test_user()
    email = user[usr.EMAIL]
    set_auth_key(email)
    with mock.patch('user_auth.utils.now') as mock_now:
        mock_now.return_value = user[usr.ISSUE_TIME] + AUTH_KEY_TTL + timedelta(
            minutes=1
        )
        with pytest.raises(Unauthorized):
            user = usr.fetch_user(email)
            valid_key(user[usr.KEY])
