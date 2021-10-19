"""
Contains methods, classes, and constants that may be imported into
other packages.
"""
import http.client as http_client
import flask

import subscriptions.stripe_payments as sp


def redirect_to_payment_provider():
    return flask.redirect(
        sp.setup_checkout(),
        http_client.SEE_OTHER,
    )
