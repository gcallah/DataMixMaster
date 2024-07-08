"""
Endpoints for journal management.
"""
from http import HTTPStatus

from flask import request
from flask_restx import Namespace, Resource, fields

import werkzeug.exceptions as wz

from common.api_common import get_auth_key_from_request
from security.auth_key import fetch_user_by_key
from api_server.consts import (
    CREATE,
    EDIT,
    FIELDS,
    FORM,
    JOURNAL,
    MAP,
    MESSAGE,
    RETRIEVE,
)

import journal.text.fields as tflds
from journal.text.fields import EDITOR, TEXT
import journal.text.form as tform
# import journal.text.update_form as uform
import journal.text.query as tqry
import journal.manuscripts.fields as mflds
import journal.manuscripts.add_form as mafrm
import journal.manuscripts.query as mqry

from templates.fields import (
    CODE,
)

from journal.manuscripts.fields import (
    ABSTRACT,
    AUTHORS,
    TEXT_ENTRY,
    TEXT_FILE,
    TITLE,
    WCOUNT,
)

from journal.manuscripts.status import (
    STATUS_MAP,
)

from security.auth_key import AUTH
import security.sec_manager as sm

api = Namespace(JOURNAL, 'Web-based journal manager.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')
MANU = 'manuscripts'
STATUS = 'status'


JOURNAL_TEXT_FIELDS = 'Journal text fields'


@api.route(f'/{TEXT}/{FIELDS}')
class JournalTextFields(Resource):
    """
    Get the journal text fields.
    """
    def get(self):
        """
        Get the journal text fields.
        """
        return {JOURNAL_TEXT_FIELDS: tflds.get_flds()}


JOURNAL_TEXT_FORM = 'Journal text add/query/update form'


@api.route(f'/{TEXT}/{FORM}')
class JournalTextForm(Resource):
    """
    Get the form for querying the journal text data.
    """
    def get(self):
        """
        Get the form for querying the journal text data.
        """
        return {JOURNAL_TEXT_FORM: tform.get_form()}


JOURNAL_TEXT_MAP = 'Journal text map'


@api.route(f'/{TEXT}/{MAP}')
class JournalTextMap(Resource):
    """
    This endpoint serves journal text data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self):
        """
        Returns journal text data.
        """
        texts = tqry.fetch_dict()
        return {JOURNAL_TEXT_MAP: texts}


UPDATE_TEXT_FLDS = api.model('UpdateText', {
    TEXT: fields.String,
    EDITOR: fields.String,
})


@api.route(f'/{TEXT}/{EDIT}/<title>')
@api.expect(parser)
class UpdateText(Resource):
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(UPDATE_TEXT_FLDS)
    def put(self, title):
        text = request.json.get(TEXT)
        editor = request.json.get(EDITOR)
        auth_key = get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.UPDATE, auth_key):
            raise wz.Forbidden('User does not have access to this feature.')
        if not editor:
            editor = fetch_user_by_key(auth_key)
        if not editor:
            raise wz.Forbidden('You do not have permission to update.')
        if not text:
            raise wz.NotAcceptable('You must pass text to update.')
        try:
            tqry.update(title, text, editor)
        except ValueError as e:
            raise wz.NotFound(f'{str(e)}')
        return {MESSAGE: 'Text updated.'}


# MANUSCRIPTS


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
        return {JOURNAL_MANU_FIELDS: mflds.get_flds()}


JOURNAL_MANU_ADD_FORM = 'Journal manuscript form'


@api.route(f'/{MANU}/{CREATE}/{FORM}')
class JournalManuAddForm(Resource):
    """
    Get the form for adding the journal manuscript data.
    """
    def get(self):
        """
        Get the form for adding the journal manuscript data.
        """
        return {JOURNAL_MANU_ADD_FORM: mafrm.get_form()}


JOURNAL_MANU_MAP = 'Journal manuscript map'


@api.route(f'/{MANU}/{MAP}')
class JournalManuMap(Resource):
    """
    This endpoint serves journal manuscript data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self):
        """
        Returns journal manuscript data.
        """
        manuscripts = mqry.fetch_dict()
        return {JOURNAL_MANU_MAP: manuscripts}


NEW_MANU_FLDS = api.model('JournalManuAdd', {
    CODE: fields.String,
    TITLE: fields.String,
    WCOUNT: fields.String,
    AUTHORS: fields.String,
    TEXT_ENTRY: fields.String,
    TEXT_FILE: fields.String,
    ABSTRACT: fields.String,
    STATUS: fields.String,
})


@api.route(f'/{MANU}/{CREATE}')
@api.expect(parser)
class JournalManuAdd(Resource):
    """
    Create a new journal manuscript.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_MANU_FLDS)
    def put(self):
        """
        Add a new manuscript entry idempotentially.
        Is that the right word? Idempotentally.
        """
        auth_key = get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.CREATE, auth_key):
            raise wz.Forbidden('User does not have access to this feature.')
        try:
            mqry.add(request.json)
        except Exception as err:
            print(err)
            raise wz.NotAcceptable(f'Manuscript creation error: {err}')
        return {MESSAGE: 'Manuscript created!'}


JOURNAL_MANU_STATUS_MAP = 'Journal manuscript status map'


@api.route(f'/{MANU}/{STATUS}/{MAP}')
class JournalManuStatusMap(Resource):
    """
    This endpoint serves journal manuscript statuses as a dict
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self):
        """
        Returns journal manuscript status data.
        """
        return {JOURNAL_MANU_STATUS_MAP: STATUS_MAP}


JOURNAL_MANU_FETCH_STATUS = 'Fetch journal manuscript by status'


@api.route(f'/{MANU}/{STATUS}/{RETRIEVE}/<status_code>')
class JournalManuStatusFetch(Resource):
    """
    This endpoint serves journal manuscripts that have a given status
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, status_code):
        """
        Returns journal manuscripts with a given status.
        """
        return mqry.fetch_by_status(status_code)
