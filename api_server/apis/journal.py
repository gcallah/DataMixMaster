"""
Endpoints for generative AI.
"""
# from http import HTTPStatus

# from flask import request
from flask_restx import Namespace, Resource  # , fields

# import werkzeug.exceptions as wz

import journal.text.fields as flds
from journal.text.fields import TEXT  # noqa 401

from api_server.consts import (
    FIELDS,
    JOURNAL,
)


api = Namespace(JOURNAL, 'Web-based journal manager.')


JOURNAL_TEXT_FIELDS = 'Journal text fields'


@api.route(f'/{flds.TEXT}/{FIELDS}')
class JournalFields(Resource):
    """
    Get the journal text fields.
    """
    def get(self):
        """
        Get the journal text fields.
        """
        return {JOURNAL_TEXT_FIELDS: flds.get_flds()}
