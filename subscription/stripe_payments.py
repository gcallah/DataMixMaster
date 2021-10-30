"""
This module serves as our interface to Stripe.

todo: rename module to "payment_provider"
"""

import stripe
import os
import copy

import user_auth as ua
import common.log as lg

# safe to put the public key in code; solely used to identify us with Stripe
_STRIPE_TEST_PUB_KEY = 'pk_test_51Jcxu6Lvefq2QYR0eUOFI0XvMa3DbcT1KVTP7A4J7HOFnEAzGybUanl0Bh1ucm2u9yc9ChXAtYYV9vuhXahS6se000GcAfLIkn'  # noqa
STRIPE_PUB_KEY = os.getenv('KOUKOU_STRIPE_PUB_KEY', _STRIPE_TEST_PUB_KEY)
# the secret key must be treated like a password, and should never be logged
# put in version control, or anywhere else that might be visible
STRIPE_SECRET_KEY = os.getenv('KOUKOU_STRIPE_SECRET_KEY')
KOUKOU_WEB = os.getenv('KOUKOU_WEB_DOMAIN', '')
PAYMENT_METHOD = 'card'
# WARNING: The curley braces below are correct. They are not for python string
# formatting. Do not replace with a session id of our own choosing.
SUCCESS_URL = KOUKOU_WEB + '/payment_success.html?session_id={CHECKOUT_SESSION_ID}'  # noqa
CANCEL_URL = KOUKOU_WEB + '/payment_cancel.html'
PRICE_FIELD = 'price'
QUANTITY_FIELD = 'quantity'
CHECKOUT_QUANTITY = 1
SUBSCR_MODE = 'subscription'

stripe.api_key = STRIPE_SECRET_KEY


class _CheckoutSession:
    """
    Contains information useful for checkout sessions.
    """

    def __init__(self, price: dict):
        session = stripe.checkout.Session.create(
            payment_method_types=[PAYMENT_METHOD],
            line_items=[
                {
                    PRICE_FIELD: price[ua.PAY_PROV_ID],
                    QUANTITY_FIELD: CHECKOUT_QUANTITY,
                }
            ],
            mode=SUBSCR_MODE,
            success_url=SUCCESS_URL,
            cancel_url=CANCEL_URL,
        )
        self.session_id: str = session.id
        self.checkout_url: str = session.url


def setup_checkout(user_email: str, tier_id: int) -> str:
    """
    Creates a Stripe session. Returns the url of the session's Stripe checkout
    page.
    """
    try:
        cs = _CheckoutSession(_get_price(tier_id))
        _set_user_session(user_email, cs.session_id)
        return cs.checkout_url
    except Exception as ex:
        # todo: handle exceptions
        raise ex


def _set_user_session(user_email: str,
                      session_id: str) -> None:
    return ua.set_pay_prov_sid(user_email, session_id)


def _get_price(tier_id: int):
    price = ua.get_tier_price_json(tier_id)
    if not price:
        # todo: handle better for client
        # probably redirect to customer portal?
        raise Exception("No price associated with tier.")
    return price


def _get_checkout_page_url(session: stripe.checkout.Session):
    """
    Get and return the checkout session's url.
    """
    return session.url


# Stripe Event Processing Constants
PAY_PROV_SID = 'id'
CUST_ID_FIELD = 'customer'
ETYPE_FIELD = 'type'
EDATA_FIELD = 'data'
EOBJ_FIELD = 'object'
ITEMS_FLD = 'items'
PRICE_FLD = 'price'
PROD_FLD = 'product'
CHECK_SESSION_PREF = 'checkout.session'
CHECK_COMP_TYPE = f'{CHECK_SESSION_PREF}.completed'
CHECK_EXP_TYPE = f'{CHECK_SESSION_PREF}.expired'
SUB_CREATE_TYPE = 'customer.subscription.created'
SUB_DEL_TYPE = 'customer.subscription.deleted'

# Our DB fields
ID = 'id'


def _get_check_sid(event):
    assert _is_check_session_event(event)
    return event[EDATA_FIELD][EOBJ_FIELD][PAY_PROV_SID]


def _get_cust_id(event):
    """
    Gets the payment provider's customer id.
    """
    return event[EDATA_FIELD][EOBJ_FIELD][CUST_ID_FIELD]


def _get_product_id(event: dict):
    items: list = event[EDATA_FIELD][EOBJ_FIELD][ITEMS_FLD][EDATA_FIELD]
    if len(items) == 0:
        # todo: custom werkzurg exception; improve message
        lg.log_error("No items!")
        raise Exception("No items!")
    if len(items) > 1:
        # todo: custom werkzurg exception; improve message
        lg.log_error("Too many items!")
        raise Exception("Too many items!")
    return items[0][PRICE_FLD][PROD_FLD]


def _is_check_session_event(event) -> bool:
    return event[ETYPE_FIELD].startswith(CHECK_SESSION_PREF)


def _handle_check_comp(event: dict):
    """
    Handles checkout complete event.
    """
    lg.log_info(f'in handle check comp: {event=}')
    ua.set_user_pay_prov_id(
        sid=_get_check_sid(event),
        user_pay_prov_id=_get_cust_id(event)
    )
    ua.clear_pay_prov_sid(_get_check_sid(event))


def _handle_check_exp(event: dict):
    """
    Handles checkout expiration event.
    """
    lg.log_info(f'in handle check exp: {event=}')
    ua.clear_pay_prov_sid(_get_check_sid(event))


def _handle_sub_create(event: dict):
    """
    Handles a subscription creation event.
    """
    tier = ua.get_tier_by_ppid(_get_product_id(event))  # noqa
    ua.set_user_tier(_get_cust_id(event), tier[ID])


def _handle_sub_del(event: dict):
    """
    Handles a subscription deletion event.
    """
    ua.cancel_user_subscription(_get_cust_id(event))


_ETYPE_HANDLERS = {
    CHECK_COMP_TYPE: _handle_check_comp,
    CHECK_EXP_TYPE: _handle_check_exp,
    SUB_CREATE_TYPE: _handle_sub_create,
    SUB_DEL_TYPE: _handle_sub_del,
}


def process_webhook(event: dict):
    etype = event[ETYPE_FIELD]
    if etype not in _ETYPE_HANDLERS:
        raise Exception(f"Event type {etype} not handled.")
    _ETYPE_HANDLERS[etype](event)


# Test Helpers
TEST_PRODUCT_ID = 'test_product_id'
TEST_SESSION_ID = 'test_session_id'
TEST_CUST_ID = 'test_cust_id'
_TEST_SUCCESS_EVENT = {
    ETYPE_FIELD: CHECK_COMP_TYPE,
    EDATA_FIELD: {
        EOBJ_FIELD: {
            PAY_PROV_SID: 'temp_sid (should be replaced for test)'
        }
    }
}
_TEST_SUB_CREATED_EVENT = {
    ETYPE_FIELD: SUB_CREATE_TYPE,
    EDATA_FIELD: {
        EOBJ_FIELD: {
            CUST_ID_FIELD: TEST_CUST_ID,
            ITEMS_FLD: {
                EDATA_FIELD: [{
                    PRICE_FLD: {
                        PROD_FLD: TEST_PRODUCT_ID
                    }
                }]
            }
        }
    }
}
_TEST_SUB_DEL_EVENT = {
    ETYPE_FIELD: SUB_DEL_TYPE,
    EDATA_FIELD: {
        EOBJ_FIELD: {
            CUST_ID_FIELD: TEST_CUST_ID,
        }
    }
}
_RAND_STR_LENGTH = 6


def get_test_checkout_success_event():
    event = copy.deepcopy(_TEST_SUCCESS_EVENT)
    event[EDATA_FIELD][EOBJ_FIELD][PAY_PROV_SID] = TEST_SESSION_ID
    event[EDATA_FIELD][EOBJ_FIELD][CUST_ID_FIELD] = TEST_CUST_ID
    return event


def get_test_sub_created_event():
    return copy.deepcopy(_TEST_SUB_CREATED_EVENT)


def get_test_sub_del_event():
    return copy.deepcopy(_TEST_SUB_DEL_EVENT)
