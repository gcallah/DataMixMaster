"""
Contains methods, classes, and constants that may be imported into
other packages.
"""
import http.client as http_client
import flask

import subscriptions.stripe_payments as sp

PRICE_LOOKUP_KEY = 'price_lookup_key'


def redirect_to_payment_provider(args: dict):
    """
    Redirects client to our payment provider's checkout page for their chosen
    subscription type.
    """
    return flask.redirect(
        sp.setup_checkout(),
        http_client.SEE_OTHER,
    )
