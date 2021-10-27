"""

"""

import contextlib
import unittest.mock as mock

import subscription.stripe_payments as sp
import user_auth as ua

TEST_SESSION_ID = 'mock_session_id'
TEST_CHECKOUT_URL = ''
TEST_EMAIL = 'test@koukoudata.com'
TEST_TIER_ABBR = 'test'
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
    'user_auth.update_pay_prov_session_id',
    return_value=''
)
@mock.patch(
    'user_auth.get_tier_price_json',
    return_value=MOCK_PRICE
)
def test_setup_checkout_set_user_session_id(
        get_tier_price_json,
        update_pay_prov_session_id,
        checkout_session
):
    """
    Test that when we setup a checkout session, we also make a call
    to save that session to the user database.
    """
    sp.setup_checkout(TEST_EMAIL, TEST_TIER_ABBR)
    update_pay_prov_session_id.assert_called_once_with(
        TEST_EMAIL,
        TEST_SESSION_ID
    )
