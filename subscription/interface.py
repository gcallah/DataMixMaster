"""
Contains methods, classes, and constants that may be imported into
other packages.
"""
import http.client as http_client
import flask

import subscription.stripe_payments as sp

TIER_ID = 'tier_id'
USER_EMAIL = 'user_email'


def redirect_to_pay_prov(args: dict):
    """
    Redirects client to our payment provider's checkout page for their chosen
    subscription type.
    """
    return flask.redirect(
        sp.setup_checkout(
            args.get(USER_EMAIL),
            args.get(TIER_ID)
        ),
        http_client.SEE_OTHER,
    )


def pay_prov_webhook(headers: dict, body: str):
    event = sp.get_event(headers, body)
    sp.process_webhook(event)
    return http_client.OK


def redirect_to_customer_portal(args: dict):
    """
    Redirects client to payment provider's customer portal.
    """
    return flask.redirect(
        sp.setup_customer_portal(
            args.get(USER_EMAIL)
        ),
        http_client.SEE_OTHER,
    )
