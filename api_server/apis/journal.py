"""
Endpoints for journal management.
"""
import os
import sys

from http import HTTPStatus

from urllib.parse import unquote

from flask import request
from flask_restx import Namespace, Resource, fields

import werkzeug.exceptions as wz
from werkzeug.utils import secure_filename

import pypandoc as pdc

from backendcore.common.constants import AUTH # noqa E402
from backendcore.data.fields import ( # noqa E402
    CODE,
)
from backendcore.data.form_filler import (
    TXT,
    HTML,
    MD,
    DOCX,
)
from backendcore.security.auth_key import fetch_user_id_by_key
import backendcore.security.sec_manager as sm # noqa E402
import backendcore.common.time_fmts as tfmt

import common.api_common as acmn

from common.api_common import get_auth_key_from_request

from api_server.consts import (
    CREATE,
    DELETE,
    EDIT,
    FIELDS,
    FORM,
    JOURNAL,
    MAP,
    MESSAGE,
    RETRIEVE,
)


proj_dir = None


def add_journal_to_path():
    global proj_dir
    proj_dir = os.environ.get('KOUKOU_HOME', '')
    sys.path.insert(1, f'{proj_dir}/journal')


add_journal_to_path()


from journal.journal_common.constants import ( # noqa E402
    MASTHEAD,
)
import journal.manuscripts.fields as mflds # noqa E402
import journal.manuscripts.add_form as mafrm # noqa E402
import journal.manuscripts.query as mqry # noqa E402
import journal.manuscripts.dashboard as mdsh # noqa E402
import journal.people.fields as pflds # noqa E402
import journal.people.form as pfrm # noqa E402
import journal.people.query as pqry # noqa E402
import journal.people.roles as rls # noqa E402
import journal.text.fields as tflds # noqa E402
from journal.text.fields import EDITOR, TEXT # noqa E402
import journal.text.form as tform # noqa E402
import journal.text.query as tqry # noqa E402

from journal.manuscripts.fields import ( # noqa E402
    ABSTRACT,
    AUTHORS,
    LAST_UPDATED,
    SUBMISSION,
    TEXT_ENTRY,
    TEXT_FILE,
    TITLE,
    WCOUNT,
)

from journal.manuscripts.status import ( # noqa E402
    STATUS_MAP,
    SUBMITTED,
)

from journal.manuscripts.fields import ( # noqa E402
    STATUS,
)

api = Namespace(JOURNAL, 'Web-based journal manager.')
parser = api.parser()
MANU = 'manuscripts'
DASHCOLUMNS = 'dashcolumns'

JOURNAL_TEXT_FIELDS = 'Journal text fields'


@api.route(f'/{TEXT}/{FIELDS}')
class TextFields(Resource):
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
class TextForm(Resource):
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
class TextMap(Resource):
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
class TextEdit(Resource):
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
            editor = fetch_user_id_by_key(auth_key)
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
class ManuFields(Resource):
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
class ManuAddForm(Resource):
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
class ManuMap(Resource):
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
    TITLE: fields.String,
    WCOUNT: fields.String,
    AUTHORS: fields.String,
    SUBMISSION: fields.String,
    ABSTRACT: fields.String,
    STATUS: fields.String,
})


MANUSCRIPTS_DIR = f'{proj_dir}/journal/manuscripts'
UPLOAD_DIR = f'{MANUSCRIPTS_DIR}/original_submissions'
ALLOWED_EXTENSIONS = [TXT, DOCX, MD, HTML]


def get_valid_exts():
    return ALLOWED_EXTENSIONS


def get_file_ext(filename):
    if '.' not in filename:
        return None
    return '.' + filename.rsplit('.', 1)[1].lower()


def get_file_base(filename):
    if '.' not in filename:
        return filename
    return filename.rsplit('.', 1)[0]


def valid_file(filename):
    return get_file_ext(filename) in get_valid_exts()


def is_valid_sub(form, filename=None):
    try:
        if form.get(TEXT_ENTRY, ''):
            return True
        elif filename:
            if not valid_file(filename):
                raise ValueError('Error: valid file types are: '
                                 + f'{get_valid_exts()}')
            else:
                return True
        else:
            raise ValueError('Error: no submission')
    except Exception as err:
        print(err)
        raise ValueError(f'Manuscript creation error: {err}')


def get_sub(form, file=None):
    try:
        if form.get(TEXT_ENTRY, ''):
            return form.get(TEXT_ENTRY)
        elif file:
            return process_file(file)
        else:
            raise ValueError('Error: no submission')
    except Exception as err:
        print(err)
        raise ValueError(f'Manuscript creation error: {err}')


def process_file(file):
    output = ''
    if file:
        filename = secure_filename(file.filename)
        if get_file_ext(filename) == TXT:
            # If it's a .txt file, just change the extension
            filename = get_file_base(filename) + MD
        file.save(os.path.join(UPLOAD_DIR, filename))
        filepath = f'{UPLOAD_DIR}/{filename}'
        output = pdc.convert_file(filepath, 'md')
    return output


@api.route(f'/{MANU}/{CREATE}')
@api.expect(parser)
class ManuAdd(Resource):
    """
    Create a new journal manuscript.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_MANU_FLDS)
    def put(self):
        """
        Add a new manuscript entry in an idempotent kind of way.
        """
        auth_key = get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.CREATE, auth_key):
            raise wz.Forbidden('User does not have access to this feature.')
        try:
            filename = None
            form = request.form.to_dict()
            file = request.files.get(TEXT_FILE, None)
            if file:
                filename = file.filename
            if is_valid_sub(form, filename):
                form[SUBMISSION] = get_sub(form, file)
            if not form[SUBMISSION]:
                if not file:
                    wz.NotAcceptable('No file or text submitted')
            form[STATUS] = SUBMITTED
            form[LAST_UPDATED] = tfmt.datetime_to_iso(tfmt.now())
            mqry.add(form)
        except Exception as err:
            print(err)
            raise wz.NotAcceptable(f'Manuscript creation error: {err}')
        return {MESSAGE: 'Manuscript created!'}


@api.route(f'/{MANU}/{DELETE}/<code>')
@api.expect(parser)
class ManuscriptDelete(Resource):
    """
    Deletes an existing manuscript.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def delete(self, code):
        auth_key = get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.DELETE, auth_key):
            raise wz.Forbidden('Invalid auth-key.')
        try:
            mqry.delete(code)
            return {MESSAGE: 'Manuscript entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


JOURNAL_MANU_STATUS_MAP = 'Journal manuscript status map'


@api.route(f'/{MANU}/{STATUS}/{MAP}')
class ManuStatusMap(Resource):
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
class ManuStatusFetch(Resource):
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


JOURNAL_MANU_STATUS_EDIT = 'Set a journal manuscript state'

# EDIT_MANU_FLDS = api.model('EditTemplateEntry', {
#     OBJ_ID_NM: fields.String,
#     STATUS: fields.String,
# })


@api.route(f'/{MANU}/{STATUS}/{EDIT}/<status_code>/<manu_id>')
@api.expect(parser)
class ManuStatusUpdate(Resource):
    """
    Update a single manuscript's status.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    # @api.expect(EDIT_MANU_FLDS)
    def put(self, manu_id, status_code):
        auth_key = acmn.get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.UPDATE, auth_key):
            # if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not mqry.set_status(manu_id, status_code):
                raise wz.NotFound(f'{status_code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating code: {e}')
        return {MESSAGE: 'Manuscript entry updated.'}


JOURNAL_MANU_COLUMNS_MAP = "Journal manuscript dashboard columns map"


@api.route(f'/{MANU}/{DASHCOLUMNS}/{MAP}')
class ManuColumnsMap(Resource):
    """
    This endpoint serves journal manuscript dashboard columns as a dict
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self):
        """
        Returns journal manuscript dashboard columns data.
        """
        return {JOURNAL_MANU_COLUMNS_MAP: mdsh.get_choices()}


# People

PEOPLE = 'People'
PEOPLE_FIELDS = 'People fields'


@api.route(f'/{PEOPLE}/{FIELDS}')
class PeopleFields(Resource):
    """
    Get the People fields.
    """
    def get(self):
        """
        Get the People fields.
        """
        return {PEOPLE_FIELDS: pflds.get_flds()}


PEOPLE_FORM = 'People query form'


@api.route(f'/{PEOPLE}/{FORM}')
class PeopleForm(Resource):
    """
    Get the form for querying the People data.
    """
    def get(self):
        """
        Get the form for querying the People data.
        """
        return {PEOPLE_FORM: pfrm.get_form()}


@api.route(f'/{PEOPLE}/{MAP}')
class PeopleMap(Resource):
    """
    This endpoint serves People data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=pfrm.get_form_descr())
    def get(self):
        """
        Returns People data.
        """
        args = acmn.get_args_from_req(request)
        name = args.get(pflds.NAME)
        role = args.get('role')
        if name:
            name = unquote(args.get(pflds.NAME))
        people = pqry.fetch_all_or_some(name=name, role=role)
        return {PEOPLE: people}


PEOPLE_ADD_FLDS = api.model('AddNewPeopleEntry', {
    pflds.NAME: fields.String,
    pflds.EMAIL: fields.String,
    pflds.AFFILIATION: fields.String,
    rls.AU: fields.Boolean,
    rls.ED: fields.Boolean,
    rls.RE: fields.Boolean,
})


PEOPLE_ADD_FORM = 'People Add Form'


@api.route(f'/{PEOPLE}/{CREATE}/{FORM}')
class PeopleAddForm(Resource):
    """
    Form to add a new person to the journal database.
    """
    def get(self):
        return {PEOPLE_ADD_FORM: pfrm.get_form()}


@api.route(f'/{PEOPLE}/{CREATE}')
@api.expect(parser)
class PeopleAdd(Resource):
    """
    Add a person to the journal db.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(PEOPLE_ADD_FLDS)
    def put(self):
        """
        Add a person.
        """
        jdata = request.json
        auth_key = get_auth_key_from_request(request)
        if not sm.is_valid_auth_key(sm.JOURNAL, sm.CREATE, auth_key):
            raise wz.Forbidden('Invalid auth-key.')
        try:
            pqry.add(jdata)
        except Exception as err:
            raise wz.NotAcceptable(f'People entry initialization error: '
                                   f'{err=}')
        return {MESSAGE: 'People entry added!'}


@api.route(f'/{PEOPLE}/{DELETE}/<code>')
@api.expect(parser)
class PeopleDelete(Resource):
    """
    Deletes an existing person.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    def delete(self, code):
        # auth_key = get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.PEOPLE, sm.DELETE, auth_key):
        if False:
            raise wz.Forbidden('Invalid auth-key.')
        try:
            pqry.delete(code)
            return {MESSAGE: 'People entry deleted!'}
        except ValueError:
            raise wz.NotFound(f'Term not found: {code}')


@api.route(f'/{PEOPLE}/{RETRIEVE}/<code>')
class PeopleRetrieve(Resource):
    """
    Get a single person.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, code):
        entry = pqry.fetch_by_key(code)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No template entry with {code=}')


EDIT_PEOPLE_FLDS = api.model('EditPeopleEntry', {
    CODE: fields.String,
})


@api.route(f'/{PEOPLE}/{EDIT}/<code>')
@api.expect(parser)
class PeopleEdit(Resource):
    """
    Edit a single person.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Entry not found')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(EDIT_PEOPLE_FLDS)
    def put(self, code):
        jdata = request.json
        # auth_key = get_auth_key_from_request(request)
        # if not sm.is_valid_auth_key(sm.PEOPLE, sm.UPDATE, auth_key):
        if False:
            # Put the line two above back if you need security.
            raise wz.Forbidden('Invalid auth-key.')
        try:
            if not pqry.update(code, jdata):
                raise wz.NotFound(f'{code=} not found for updating')
        except ValueError as e:
            raise wz.NotAcceptable(f'Error updating user: {e}')
        return {MESSAGE: 'People entry updated.'}


@api.route(f'/{PEOPLE}/{MASTHEAD}')
class PeopleMasthead(Resource):
    """
    Get the form for querying the People data.
    """
    def get(self):
        """
        Get the people data for the journal masthead.
        """
        return {MASTHEAD: pqry.get_masthead()}
