# Copyright © 2021 API MixMaster LLC. All rights reserved.

from data import db_builder
import pytest


# TODO
@pytest.mark.skip("Not yet implemented")
def test_path():
    """
    Tests the path of the database
    """
    pass


def test_create_db():
    """
    Tests the create_db function in db_builder
    """
    assert db_builder.create_db()


def test_add_user_not_exists():
    """
    Tests the add_user function in db_builder
    with a user that does not already exist
    """
    assert db_builder.add_user("leo@gmail.com",
                               "totallySecurePassword",
                               "Leo",
                               "Liu")
    assert db_builder.remove_user("leo@gmail.com",
                                  "totallySecurePassword")


def test_add_user_alredy_exists():
    """
    Tests the add_user function in db_builder
    with a user email that already exists
    """
    db_builder.add_user("leo2@gmail.com",
                        "totallyLegitPassword",
                        "Leo",
                        "Liu II")
    assert not db_builder.add_user("leo2@gmail.com",
                                   "totallyLegitPassword",
                                   "Leo",
                                   "Liu II")
    assert db_builder.remove_user("leo2@gmail.com",
                                  "totallyLegitPassword")
