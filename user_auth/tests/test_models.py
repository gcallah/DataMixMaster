# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests user_auth/models.py.
"""

from user_auth.models import User
from user_auth.tests.helpers import gen_email


def test_get_user(session):
    """
    Test that we can get a User with User's getter.
    """
    email = gen_email()
    session.add(User(email=email,
                     first_name='user',
                     last_name='name',
                     password='pw',
                     salt='salt'))
    session.commit()
    user = User.get(email)
    assert user.email == email


def test_get_non_extant_user(session):
    """
    Test case where we try to get a user who is not in the DB.
    """
    user = User.get(gen_email())
    assert user is None
