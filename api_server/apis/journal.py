"""
Endpoints for journal management.
"""
# from http import HTTPStatus

# from flask import request
from flask_restx import Namespace, Resource  # , fields

# import werkzeug.exceptions as wz

import journal.text.fields as textflds
from journal.text.fields import TEXT  # noqa 401
import journal.text.form as textform
import journal.manuscripts.fields as manuflds
# import journal.manuscripts.submit_form as manusubmitform

from api_server.consts import (
    FIELDS,
    FORM,
    JOURNAL,
)


api = Namespace(JOURNAL, 'Web-based journal manager.')
MANU = 'Manuscripts'


JOURNAL_TEXT_FIELDS = 'Journal text fields'


@api.route(f'/{textflds.TEXT}/{FIELDS}')
class JournalTextFields(Resource):
    """
    Get the journal text fields.
    """
    def get(self):
        """
        Get the journal text fields.
        """
        return {JOURNAL_TEXT_FIELDS: textflds.get_flds()}


JOURNAL_TEXT_FORM = 'Journal text add/query/update form'


@api.route(f'/{textflds.TEXT}/{FORM}')
class JournalTextForm(Resource):
    """
    Get the form for querying the journal text data.
    """
    def get(self):
        """
        Get the form for querying the journal text data.
        """
        return {JOURNAL_TEXT_FORM: textform.get_form()}


JOURNAL_MANU_FIELDS = 'Journal manuscript fields'


@api.route(f'/{MANU}/{FIELDS}')
class JournalManuFields(Resource):
    """
    Get the journal manuscript fields
    """
    def get(self):
        """
        Get the journal manuscript fields
        """
        return {JOURNAL_TEXT_FIELDS: manuflds.get_flds()}


JOURNAL_MANU_SUBMIT_FORM = 'Journal manuscript form'
