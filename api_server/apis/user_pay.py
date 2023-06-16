"""
User payment endpoints.
"""
from flask import request

from flask_restx import Namespace
import flask_restx as frx

import subscription as sb

from api_server.consts import (
    USER_PAY,
)

PAY_PROV_WEBHOOK = '/pay_prov_webhook'

api = Namespace(USER_PAY, 'Endpoints relating to users paying us.')


@api.route(PAY_PROV_WEBHOOK)
class PayProvWebhook(frx.Resource):
    """
    Webhook for our payment provider's use.
    """
    def post(self):
        return sb.pay_prov_webhook(
            request.headers,
            request.get_data(as_text=True)
        )
