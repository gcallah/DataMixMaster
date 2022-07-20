"""
For testing the stripe payments module.
"""
import unittest.mock as mock
import pytest

import subscription.stripe_payments as sp
import user_auth as ua
import data.users as usr


TEST_CHECKOUT_URL = ''
TEST_EMAIL = 'test@koukoudata.com'
TEST_TIER_ID = 91
MOCK_PRICE = {
    ua.PAY_PROV_ID: 'test_id'
}


@pytest.fixture()
def user():
    usr.create_test_user()
    yield usr.fetch_user(usr.TEST_EMAIL)
    usr.del_user(usr.TEST_EMAIL)


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
@mock.patch(
    'subscription.stripe_payments._CheckoutSession',
    return_value=mock.Mock(
        session_id=sp.TEST_SESSION_ID,
        checkout_url=TEST_CHECKOUT_URL
    ),
)
@mock.patch(
    'user_auth.get_tier_price_json',
    return_value=MOCK_PRICE
)
def test_setup_checkout_set_user_session_id(
        get_tier_price_json,
        checkout_session,
        user,
):
    """
    Test that when we setup a checkout session,
    we save that session to the user database.
    """
    sp.setup_checkout(user[usr.EMAIL], TEST_TIER_ID)
    user = usr.fetch_user(user[usr.EMAIL])
    assert user[usr.PAY_PROV_SID] == sp.TEST_SESSION_ID


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
def test_checkout_success_webhook():
    """
    Test handling a checkout sucess webhook.
    """
    user = usr.create_test_user_with_pay_prov_sid(sid=sp.TEST_SESSION_ID)
    event = sp.get_test_checkout_success_event()
    sp.process_webhook(event)
    user = usr.fetch_user(usr.TEST_EMAIL)
    assert user[usr.PAY_PROV_USER_ID] == sp.TEST_CUST_ID
    assert user[usr.PAY_PROV_SID] is None
    usr.del_user(usr.TEST_EMAIL)


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
@mock.patch('user_auth.get_tier_by_ppid')
@mock.patch('user_auth.set_user_tier')
def test_subscription_creation_webhook(set_user_tier, get_tier_by_ppid):
    """
    Test that we activate the user's subscription and clear the user's session
    id.
    """
    event = sp.get_test_sub_created_event()
    get_tier_by_ppid.return_value = {
        sp.ID: TEST_TIER_ID
    }
    sp.process_webhook(event)
    set_user_tier.assert_called_once_with(
        sp.TEST_CUST_ID,
        TEST_TIER_ID
    )


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
@mock.patch('user_auth.cancel_user_subscription')
def test_sub_delete_webhook(cancel_user_subscription):
    """
    Test that we activate the user's subscription and clear the user's session
    id.
    """
    event = sp.get_test_sub_del_event()
    sp.process_webhook(event)
    cancel_user_subscription.assert_called_once_with(
        sp.TEST_CUST_ID,
    )


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
@mock.patch('user_auth.get_tier_by_ppid')
@mock.patch('user_auth.set_user_tier')
def test_sub_update_active(set_user_tier, get_tier_by_ppid):
    """
    Test that we get a subscription update event where the status is active.
    """
    event = sp.get_sub_up_active()
    get_tier_by_ppid.return_value = {
        sp.ID: TEST_TIER_ID
    }
    sp.process_webhook(event)
    set_user_tier.assert_called_once_with(
        sp.TEST_CUST_ID,
        TEST_TIER_ID
    )


@pytest.mark.skip(
    'The stripe checkout module is in the middle of a DB cutover'
)
@mock.patch('user_auth.cancel_user_subscription')
def test_sub_update_canceled(cancel_user_subscription):
    """
    Test that we activate the user's subscription and clear the user's session
    id.
    """
    event = sp.get_sub_up_cancel()
    sp.process_webhook(event)
    cancel_user_subscription.assert_called_once_with(
        sp.TEST_CUST_ID,
    )
