"""
Endpoints for generative AI.
"""
# from http import HTTPStatus

# from flask import request
from flask_restx import Namespace, Resource  # , fields

# import werkzeug.exceptions as wz

import journal.text.fields as flds
from journal.text.fields import TEXT  # noqa 401
import journal.text.form as form

from api_server.consts import (
    FIELDS,
    FORM,
    JOURNAL,
)


api = Namespace(JOURNAL, 'Web-based journal manager.')


JOURNAL_TEXT_FIELDS = 'Journal text fields'


@api.route(f'/{flds.TEXT}/{FIELDS}')
class JournalTextFields(Resource):
    """
    Get the journal text fields.
    """
    def get(self):
        """
        Get the journal text fields.
        """
        return {JOURNAL_TEXT_FIELDS: flds.get_flds()}


JOURNAL_TEXT_FORM = 'Journal text add/query/update form'


@api.route(f'/{flds.TEXT}/{FORM}')
class JournalTextForm(Resource):
    """
    Get the form for querying the journal text data.
    """
    def get(self):
        """
        Get the form for querying the journal text data.
        """
        return {JOURNAL_TEXT_FORM: form.get_form()}
