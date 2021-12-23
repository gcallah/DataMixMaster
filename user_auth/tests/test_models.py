# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests user_auth/models.py.
"""

import pytest
import user_auth.models as mdls
from user_auth.models import User, get_all_users_json
from user_auth.tests.helpers import gen_email


def test_get_users():
    """
    Test that we can load all users.
    """
    assert isinstance(mdls.get_all_users(), list)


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
    assert isinstance(mdls.get_tier_price_json(tier.id), dict)


def test_get_all_users(tables):
    assert isinstance(get_all_users_json(), list)


def test_set_pay_prov_sid(tables, user):
    """
    Test that we can set a user's payment provider session id.
    """
    test_session_id = 'test_session_id'
    assert user.pay_prov_session_id is None
    mdls.set_pay_prov_sid(
        user.email,
        test_session_id
    )
    assert User.get(user.email).pay_prov_session_id == test_session_id


def test_clear_pay_prov_sid(tables, user_w_sid):
    """
    Test that we can clear a user's payment provider session id.
    """
    assert user_w_sid.pay_prov_session_id is not None
    mdls.clear_pay_prov_sid(
        user_w_sid.pay_prov_session_id
    )
    assert User.get(user_w_sid.email).pay_prov_session_id is None


def test_set_user_pay_prov_id(tables, user_w_sid):
    """
    Test that we can set a user's payment provider id.
    """
    assert user_w_sid.pay_prov_session_id is not None
    assert user_w_sid.pay_prov_id is None
    test_pay_prov_id = 'test_customer_id'
    mdls.set_user_pay_prov_id(
        user_w_sid.pay_prov_session_id,
        test_pay_prov_id
    )
    assert User.get(user_w_sid.email).pay_prov_id == test_pay_prov_id


def test_get_tier_by_ppid(tables, tier_w_ppid):
    ret = mdls.get_tier_by_ppid(tier_w_ppid.pay_prov_id)
    assert mdls.ID in ret
    assert mdls.NAME in ret


def test_set_user_tier(tables, tier, user_w_ppid):
    assert User.get(user_w_ppid.email).tier_id != tier.id
    mdls.set_user_tier(user_w_ppid.pay_prov_id, tier.id)
    assert User.get(user_w_ppid.email).tier_id == tier.id


def test_cancel_user_subscription(tables, user_w_ppid):
    assert User.get(user_w_ppid.email).tier_id is None
    mdls.cancel_user_subscription(user_w_ppid.pay_prov_id)
    assert User.get(user_w_ppid.email).tier_id == mdls.DEF_TIER_ID


NON_EXTANT_USER_EMAIL = 'email not in db'


def test_get_user_json(tables, user):
    assert isinstance(mdls.get_user_json(user.email), dict)
    with pytest.raises(Exception):
        mdls.get_user_json(NON_EXTANT_USER_EMAIL)
