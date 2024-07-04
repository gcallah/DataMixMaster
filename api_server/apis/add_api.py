"""
Geographical endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import pymongo as pm

import werkzeug.exceptions as wz

import api_data.api_query as aqry

from common.api_common import get_auth_key_from_request

import datasource.ds_adder as adder

from security.auth_key import AUTH
import security.sec_manager as sc
from security.sec_manager import ADD_DSRC, CREATE

import api_server.consts as aconst

from api_server.consts import (
    ADD_API,
    FORM,
    LIST,
    MESSAGE,
    PASS_PHRASE,
    USER,
)

api = Namespace(ADD_API, 'Endpoints about adding an API.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')


# This is a sample: other fields are possible.
# We do not validate against this model.
NEW_DS_FLDS = api.model('AddNewDataSource', {
    "user": fields.String,
    "pass_phrase": fields.String,
    "name": fields.String,
    "cat_code": fields.String,
    "freq": fields.String,
    "domain": fields.String,
    "descr": fields.String,
    "creator": fields.String,
    "cite": fields.String,
})


@api.route(f'/{aconst.CREATE}/<source>')
@api.expect(parser)
class AddNewDataSource(Resource):
    """
    Add a new data source to the db and cache.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE, 'Not acceptable')
    @api.expect(NEW_DS_FLDS)
    def put(self, source):
        """
        Add a new data source.
        Should be idempotent!
        The model offered is only a sample: other fields are possible.
        """
        auth_key = get_auth_key_from_request(request)
        jdata = request.json
        phrase = jdata.get(PASS_PHRASE, '')
        user = jdata.get(USER, '')
        if phrase:
            del jdata[PASS_PHRASE]
        if not sc.is_action_ok(ADD_DSRC, CREATE, user, phrase, auth_key):
            raise wz.Forbidden(f'{user} does not have access to this feature.')
        new_dsrc = None
        try:
            new_dsrc = aqry.add(jdata, source, user, phrase)
            if new_dsrc is None:
                print('Raising error cause new_dsrc is None')
                raise wz.NotAcceptable(f'Data for {source} was not accepted.')
        except ValueError as e:
            print(f'Error adding dsrc: {str(e)}')
            raise wz.NotAcceptable(str(e))
        except pm.errors.DuplicateKeyError:
            raise wz.NotAcceptable('Trying to create duplicate datasource.')
        except Exception as err:
            print(f'Error adding dsrc: {str(err)}')
            raise wz.NotAcceptable(f'Data source initialization error: {err=}')
        return {MESSAGE: 'Data source added!'}


@api.route(f'/{FORM}/{LIST}')
class ListAPIForms(Resource):
    """
    What types of APIs can a user add?
    Find out here!
    """
    def get(self):
        return {'Add APIs Menu':
                adder.get_source_map()}


@api.route(f'/{FORM}/<source>')
class APIForm(Resource):
    """
    Fetches form for creating a new API.
    """
    def get(self, source):
        """
        Fetches form for creating a new API.
        """
        return {
            "Add API form": adder.get_form_flds(source),
        }
