# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests user_auth/models.py.
"""

import user_auth.models as mdls
from user_auth.models import User, get_all_users_json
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
    user = User.get(user_id=user.id)
    assert user.email == email


def test_get_non_extant_user(session):
    """
    Test case where we try to get a user who is not in the DB.
    """
    user = User.get(gen_email())
    assert user is None


def test_user_save(tables):
    """
    Test that the User save method can insert and update.
    """
    email = gen_email()
    user_attrs = {
        'email': email,
        'first_name': 'user',
        'last_name': 'name',
        'password': 'pw',
        'salt': 'salt',
        'org': 'some organization'
    }
    User(**user_attrs).save()
    user = User.get(email)
    for attr in user_attrs:
        assert getattr(user, attr) == user_attrs[attr]
    user.first_name = 'new name'
    user.save()
    updated_user = User.get(email)
    assert updated_user.first_name == 'new name'


def test_get_tier_price(tables, tier):
    assert isinstance(mdls.get_tier_price_json(tier.abbr), dict)


def test_get_all_users(tables):
    assert isinstance(get_all_users_json(), list)


def test_update_pay_prov_session_id(tables, user):
    test_session_id = 'test_session_id'
    assert user.pay_prov_session_id is None
    mdls.update_pay_prov_session_id(
        user.email,
        test_session_id
    )
    assert User.get(user.email).pay_prov_session_id == test_session_id
