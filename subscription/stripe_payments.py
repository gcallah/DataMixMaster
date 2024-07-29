"""
This module serves as our interface to Stripe.

todo: rename module to "payment_provider"

WARNING: This module is in the middle of switching DBs -
it's not yet ready for prod use.
"""

import stripe
import stripe.error as stripe_error
import os
import copy

import backendcore.users.query as usr

# This user auth
# import user_auth as ua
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
ACCT_PAGE_URL = KOUKOU_WEB + '/account.html'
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
                    # TODO get price's payment provider id
                    PRICE_FIELD: None,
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
    usr.update_pay_prov_sid(user_email, session_id)


def _get_price(tier_id: int):
    price = None  # TODO:Get price by tier here.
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
EID_FLD = 'id'
EOBJ_FIELD = 'object'
ITEMS_FLD = 'items'
PRICE_FLD = 'price'
PROD_FLD = 'product'
CHECK_SESSION_PREF = 'checkout.session'
CHECK_COMP_TYPE = f'{CHECK_SESSION_PREF}.completed'
CHECK_EXP_TYPE = f'{CHECK_SESSION_PREF}.expired'
SUB_CREATE_TYPE = 'customer.subscription.created'
SUB_DEL_TYPE = 'customer.subscription.deleted'
SUB_UP_TYPE = 'customer.subscription.updated'
SUB_STATUS_FLD = 'status'
STRIPE_ACTIVE = 'active'
STRIPE_CANCELED = 'canceled'

# Our DB fields
ID = 'id'


def _get_obj(event: dict) -> dict:
    return event[EDATA_FIELD][EOBJ_FIELD]


def _get_check_sid(event):
    assert _is_check_session_event(event)
    return _get_obj(event)[PAY_PROV_SID]


def _get_cust_id(event):
    """
    Gets the payment provider's customer id.
    """
    return _get_obj(event)[CUST_ID_FIELD]


def _get_product_id(event: dict):
    items: list = _get_obj(event)[ITEMS_FLD][EDATA_FIELD]
    if len(items) == 0:
        # todo: custom werkzurg exception; improve message
        lg.log_error("No items!")
        raise Exception("No items!")
    if len(items) > 1:
        # todo: custom werkzurg exception; improve message
        lg.log_error("Too many items!")
        raise Exception("Too many items!")
    return items[0][PRICE_FLD][PROD_FLD]


def _get_status(event: dict) -> str:
    return _get_obj(event)[SUB_STATUS_FLD]


def _is_check_session_event(event) -> bool:
    return event[ETYPE_FIELD].startswith(CHECK_SESSION_PREF)


def __get_event_id(event) -> str:
    return event[EID_FLD]


def _handle_check_comp(event: dict):
    """
    Handles checkout complete event.
    """
    usr.update_pay_prov_user_id(
        _get_check_sid(event),
        _get_cust_id(event),
    )
    # sid = _get_check_sid(event)
    # TODO: clear user payment provider session id


def _handle_check_exp(event: dict):
    """
    Handles checkout expiration event.
    """
    lg.log_info(f'in handle check exp: {event=}')
    # sid = _get_check_sid(event)
    # TODO clear user payment provider session id


def _handle_sub_create(event: dict):
    """
    Handles a subscription creation event.
    """
    _upgrade_user_tier(event)


def _upgrade_user_tier(event: dict):
    _get_product_id(event)
    # TODO: get tier by product id
    # customer_id = _get_cust_id(event)
    # TODO: set user's tier


def _handle_sub_del(event: dict):
    """
    Handles a subscription deletion event.
    """
    _cancel_sub(event)


def _cancel_sub(event: dict):
    # customer_id = _get_cust_id(event)
    # TODO: Cancel the user's subscription
    pass


_SUB_UP_STATUS_HANDLERS = {
    STRIPE_ACTIVE: _upgrade_user_tier,
    STRIPE_CANCELED: _cancel_sub,
}


def _handle_sub_up(event: dict):
    """
    Handles a subscription update event.
    """
    status = _get_status(event)
    if status not in _SUB_UP_STATUS_HANDLERS:
        # todo: pick specific exception
        raise Exception(f"Encountered unexpected status ({status}) "
                        f"from event (id={__get_event_id(event)}).")
    _SUB_UP_STATUS_HANDLERS[status](event)


_ETYPE_HANDLERS = {
    CHECK_COMP_TYPE: _handle_check_comp,
    CHECK_EXP_TYPE: _handle_check_exp,
    SUB_CREATE_TYPE: _handle_sub_create,
    SUB_DEL_TYPE: _handle_sub_del,
    SUB_UP_TYPE: _handle_sub_up,
}


def process_webhook(event: dict):
    lg.log_info(f'Received event from stripe: {event}')
    etype = event[ETYPE_FIELD]
    if etype not in _ETYPE_HANDLERS:
        # todo: use less general exception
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
            PAY_PROV_SID: TEST_SESSION_ID,
            CUST_ID_FIELD: TEST_CUST_ID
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
_TEST_SUB_UP_ACTIVE_EVENT = {
    ETYPE_FIELD: SUB_UP_TYPE,
    EDATA_FIELD: {
        EOBJ_FIELD: {
            SUB_STATUS_FLD: STRIPE_ACTIVE,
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
_TEST_SUB_UP_CANCEL_EVENT = {
    ETYPE_FIELD: SUB_UP_TYPE,
    EDATA_FIELD: {
        EOBJ_FIELD: {
            SUB_STATUS_FLD: STRIPE_CANCELED,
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
    return copy.deepcopy(_TEST_SUCCESS_EVENT)


def get_test_sub_created_event():
    return copy.deepcopy(_TEST_SUB_CREATED_EVENT)


def get_sub_up_active():
    return copy.deepcopy(_TEST_SUB_UP_ACTIVE_EVENT)


def get_sub_up_cancel():
    return copy.deepcopy(_TEST_SUB_UP_CANCEL_EVENT)


def get_test_sub_del_event():
    return copy.deepcopy(_TEST_SUB_DEL_EVENT)


STRIPE_SIG_FLD = 'Stripe-Signature'
ENV_STRIPE_SECRET_FLD = 'STRIPE_WH_SECRET'


def _get_env_stripe_secret():
    return os.getenv(ENV_STRIPE_SECRET_FLD)


def get_event(headers: dict, body: str):
    # todo: write test
    try:
        event = stripe.Webhook.construct_event(
            payload=body,
            sig_header=headers.get(STRIPE_SIG_FLD),
            secret=_get_env_stripe_secret()
        )
    except ValueError:
        # todo: use less general exception
        raise Exception("Invalid payload.")
    except stripe_error.SignatureVerificationError:
        # todo: use less general exception
        raise Exception("Invalid signature.")
    return event


def setup_customer_portal(email: str):
    # TODO: user = Get user
    # if not user[ua.PAY_PROV_ID]:
    #     raise Exception("This user has not yet subscribed.")
    # session = stripe.billing_portal.Session.create(
    #     customer=user[ua.PAY_PROV_ID],
    #     return_url=ACCT_PAGE_URL,
    # )
    # return session.url
    pass
