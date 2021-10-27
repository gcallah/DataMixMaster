"""
This module serves as our interface to Stripe.
"""

import stripe
import os

import user_auth as ua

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


def setup_checkout(user_email: str, tier_abbr: str) -> str:
    """
    Creates a Stripe session. Returns the url of the session's Stripe checkout
    page.
    """
    try:
        cs = _CheckoutSession(_get_price(tier_abbr))
        _set_user_session(user_email, cs.session_id)
        return cs.checkout_url
    except Exception as ex:
        # todo: handle exceptions
        raise ex


def _set_user_session(user_email: str,
                      session_id: str) -> None:
    return ua.update_pay_prov_session_id(user_email, session_id)


def _get_price(tier_abbr: str):
    price = ua.get_tier_price_json(tier_abbr)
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


EVENT_TYPE_FIELD = 'type'
CHECK_COMP_TYPE = 'checkout.session.completed'
CHECK_EXP_TYPE = 'checkout.session.expired'


def _handle_check_comp(event: dict):
    print(f'in handle check comp: {event=}')
    return event


def _handle_check_exp(event: dict):
    print(f'in handle check exp: {event=}')
    return event


ETYPE_HANDLERS = {
    CHECK_COMP_TYPE: _handle_check_comp,
    CHECK_EXP_TYPE: _handle_check_exp
}


def process_webhook(event: dict):
    etype = event[EVENT_TYPE_FIELD]
    if etype not in ETYPE_HANDLERS:
        raise Exception(f"Event type {etype} not handled.")
    ETYPE_HANDLERS[etype](event)
