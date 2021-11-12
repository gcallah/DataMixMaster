"""
For testing the stripe payments module.
"""
import unittest.mock as mock

import subscription.stripe_payments as sp
import user_auth as ua

TEST_SESSION_ID = 'mock_session_id'
TEST_CHECKOUT_URL = ''
TEST_EMAIL = 'test@koukoudata.com'
TEST_TIER_ID = 91
MOCK_PRICE = {
    ua.PAY_PROV_ID: 'test_id'
}


@mock.patch(
    'subscription.stripe_payments._CheckoutSession',
    return_value=mock.Mock(
        session_id=TEST_SESSION_ID,
        checkout_url=TEST_CHECKOUT_URL
    ),
)
@mock.patch(
    'user_auth.set_pay_prov_sid'
)
@mock.patch(
    'user_auth.get_tier_price_json',
    return_value=MOCK_PRICE
)
def test_setup_checkout_set_user_session_id(
        get_tier_price_json,
        set_pay_prov_sid,
        checkout_session
):
    """
    Test that when we setup a checkout session, we also make a call
    to save that session to the user database.
    """
    sp.setup_checkout(TEST_EMAIL, TEST_TIER_ID)
    set_pay_prov_sid.assert_called_once_with(
        TEST_EMAIL,
        TEST_SESSION_ID
    )


@mock.patch('user_auth.clear_pay_prov_sid')
@mock.patch('user_auth.set_user_pay_prov_id')
def test_checkout_success_webhook(set_user_pay_prov_id, clear_pay_prov_sid):
    """
    Test that we activate the user's subscription and clear the user's session
    id.
    """
    event = sp.get_test_checkout_success_event()
    sp.process_webhook(event)
    set_user_pay_prov_id.assert_called_once_with(
        sid=sp.TEST_SESSION_ID,
        user_pay_prov_id=sp.TEST_CUST_ID
    )
    clear_pay_prov_sid.assert_called_once_with(
        sp.TEST_SESSION_ID
    )


@mock.patch('user_auth.get_tier_by_ppid')
@mock.patch('user_auth.set_user_tier')
def test_checkout_success_webhook(set_user_tier, get_tier_by_ppid):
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
