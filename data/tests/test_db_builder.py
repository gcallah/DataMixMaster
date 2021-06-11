# Copyright © 2021 API MixMaster LLC. All rights reserved.

from data import db_builder
import pytest
from unittest.mock import patch
from datetime import timedelta, datetime


# TODO
@pytest.mark.skip("Database location TBD")
def test_path():
    """
    Tests the path of the database
    """
    pass


def test_add_user_not_exists():
    """
    Tests the add_user function in db_builder
    with a user that does not already exist
    """
    assert db_builder.add_user("test_add_user_not_exists@gmail.com",
                               "totallySecurePassword",
                               "Leo",
                               "Liu")
    db_builder.remove_user("test_add_user_not_exists@gmail.com",
                           "totallySecurePassword")


def test_add_user_alredy_exists():
    """
    Tests the add_user function in db_builder
    with a user email that already exists
    """
    db_builder.add_user("test_add_user_alredy_exists@gmail.com",
                        "totallyLegitPassword",
                        "Leo",
                        "Liu II")
    assert not db_builder.add_user(
        "test_add_user_alredy_exists@gmail.com",
        "totallyLegitPassword",
        "Leo",
        "Liu II")
    db_builder.remove_user("test_add_user_alredy_exists@gmail.com",
                           "totallyLegitPassword")


def test_auth_user_alredy_exist_success():
    """
    Tests the auth_user function in db_builder
    with a correct email/password pair
    """
    db_builder.add_user("test_auth_user_alredy_exist_success@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert db_builder.authenticate_user(
        "test_auth_user_alredy_exist_success@gmail.com",
        "totallySecurePassword")
    db_builder.remove_user("test_auth_user_alredy_exist_success@gmail.com",
                           "totallySecurePassword")


def test_auth_user_alredy_exist_fail():
    """
    Tests the auth_user function in db_builder
    with an incorrect email/password pair
    """
    db_builder.add_user("test_auth_user_alredy_exist_fail@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert not db_builder.authenticate_user(
        "test_auth_user_alredy_exist_fail@gmail.com",
        "theWrongPassword")
    db_builder.remove_user("test_auth_user_alredy_exist_fail@gmail.com",
                           "totallySecurePassword")


def test_auth_user_not_exist():
    """
    Tests the auth_user function in db_builder
    with an unregistered user email
    """
    assert not db_builder.authenticate_user(
        "test_auth_user_not_exist@gmail.com",
        "imNotReal")


def test_remove_user_already_exist_success():
    """
    Tests the remove_user function in db_builder
    with a correct email/password pair
    """
    db_builder.add_user("test_remove_user_already_exist_success@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert db_builder.remove_user(
        "test_remove_user_already_exist_success@gmail.com",
        "totallySecurePassword")


def test_remove_user_already_exist_fail():
    """
    Tests the remove_user function in db_builder
    with an incorrect email/password pair
    """
    db_builder.add_user("test_remove_user_already_exist_fail@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert not db_builder.remove_user(
        "test_remove_user_already_exist_fail@gmail.com",
        "theWrongPassword")
    db_builder.remove_user("test_remove_user_already_exist_fail@gmail.com",
                           "totallySecurePassword")


def test_remove_user():
    """
    Tests the remove_user function in db_builder
    with an unregistered user email
    """
    assert not db_builder.remove_user("test_remove_user@gmail.com",
                                      "imNotReal")


def test_generate_new_key_success():
    """
    Tests the generate_new_key function in db_builder
    with a correct email/password pair
    """
    db_builder.add_user("test_generate_new_key_success@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert db_builder.generate_new_key(
        "test_generate_new_key_success@gmail.com",
        "totallySecurePassword") is not None
    db_builder.remove_user("test_generate_new_key_success@gmail.com",
                           "totallySecurePassword")


def test_generate_new_key_fail():
    """
    Tests the generate_new_key function in db_builder
    with an incorrect email/password pair
    """
    db_builder.add_user("test_generate_new_key_fail@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    assert db_builder.generate_new_key("test_generate_new_key_fail@gmail.com",
                                       "theWrongPassword") is None
    db_builder.remove_user("test_generate_new_key_fail@gmail.com",
                           "totallySecurePassword")


def test_auth_key_success():
    """
    Tests the auth_key function in db_builder
    with an existing, unexpired key
    """
    db_builder.add_user("test_auth_key_success@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    key = db_builder.generate_new_key("test_auth_key_success@gmail.com",
                                      "totallySecurePassword")
    assert db_builder.auth_key(key)
    db_builder.remove_user("test_auth_key_success@gmail.com",
                           "totallySecurePassword")


def test_auth_key_not_exist():
    """
    Tests the auth_key function in db_builder
    with an nonexistant key
    """
    db_builder.add_user("test_auth_key_not_exist@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    db_builder.generate_new_key("test_auth_key_not_exist@gmail.com",
                                "totallySecurePassword")
    assert not db_builder.auth_key("Lorem ipsum")
    db_builder.remove_user("test_auth_key_not_exist@gmail.com",
                           "totallySecurePassword")


@patch('data.db_builder.now')
def test_auth_key_expired(mock_now):
    """
    Tests the auth_key function in db_builder
    with an expired key
    """
    mock_now.return_value = datetime.utcnow()
    db_builder.add_user("test_auth_key_success@gmail.com",
                        "totallySecurePassword",
                        "Leo",
                        "Liu")
    key = db_builder.generate_new_key("test_auth_key_success@gmail.com",
                                      "totallySecurePassword")
    mock_now.return_value = datetime.utcnow() + \
        db_builder.TIME_TO_LIVE + timedelta(days=1)
    assert not db_builder.auth_key(key)
    db_builder.remove_user("test_auth_key_success@gmail.com",
                           "totallySecurePassword")
