"""
This is a phony endpoint module that serves as a template
for similar modules we want to create.
"""
# Real imports!
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

from api_server.consts import (
    FIELDS,
    FORM,
    MAP,
    RETRIEVE,
)

# You might need the following pair.
import backendcore.api.common as acmn

import sfa.risk_span.gross_issuance.fields as flds
import sfa.risk_span.gross_issuance.form as form
import sfa.risk_span.gross_issuance.query as qry

GROSS_ISSUANCE = 'GrossIssuance'

api = Namespace(GROSS_ISSUANCE, 'Gross Issuance.')
parser = api.parser()

GROSS_ISSUANCE_FIELDS = 'GrossIssuance fields'


@api.route(f'/{FIELDS}')
class GrossIssuanceFields(Resource):
    """
    Get the GrossIssuance fields.
    """
    def get(self):
        """
        Get the GrossIssuance fields.
        """
        return {GROSS_ISSUANCE_FIELDS: flds.get_flds()}


GROSS_ISSUANCE_FORM = 'GrossIssuance query form'


@api.route(f'/{FORM}')
class GrossIssuanceForm(Resource):
    """
    Get the form for querying the GrossIssuance data.
    """
    def get(self):
        """
        Get the form for querying the GrossIssuance data.
        """
        return {GROSS_ISSUANCE_FORM: form.get_form()}


GROSS_ISSUANCES = 'GrossIssuances'


@api.route(f'/{MAP}')
class GrossIssuanceRead(Resource):
    """
    This endpoint serves GrossIssuance data as a dict.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        """
        Returns GrossIssuance data.
        Right now the possible parameter is ignored.
        """
        args = acmn.get_args_from_req(request)
        templs = qry.fetch_by_fields(args)
        return {GROSS_ISSUANCES: templs}


@api.route(f'/{RETRIEVE}/<code>')
class GrossIssuanceRetrieve(Resource):
    """
    Get a single template entry.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, code):
        entry = qry.fetch_by_key(code)
        if entry:
            return entry
        else:
            raise wz.NotFound(f'No template entry with {code=}')
