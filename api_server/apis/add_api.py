"""
Geographical endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import pymongo as pm

import werkzeug.exceptions as wz

from backendcore.api.common import get_auth_key_from_request
from backendcore.common.constants import AUTH
import backendcore.security.sec_manager2 as sm2
from backendcore.security.constants import ADD_DSRC

import api_data.api_query as aqry


import datasource.ds_adder as adder

from api_server.consts import (
    ADD_API,
    CREATE,
    FORM,
    LIST,
    MESSAGE,
    PASS_PHRASE,
    USER,
)

api = Namespace(ADD_API, 'Endpoints about adding an API.')
parser = api.parser()
parser.add_argument(AUTH, location='headers')


TEST_SOURCE = 'FRED'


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


@api.route(f'/{CREATE}/<source>')
@api.expect(parser)
class AddNewDataSource(Resource):
    """
    Add a new data source to the db and cache.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_ACCEPTABLE.value, 'Not acceptable')
    @api.expect(NEW_DS_FLDS)
    def put(self, source):
        """
        Add a new data source.
        Should be idempotent!
        The model offered is only a sample: other fields are possible.
        """
        auth_key = get_auth_key_from_request(request)
        jdata = request.json
        user = jdata.get(USER, '')
        phrase = jdata.get(PASS_PHRASE, '')
        if phrase:
            del jdata[PASS_PHRASE]
        print(ADD_DSRC)
        print(sm2.CREATE)
        print(user)
        print(auth_key)
        if not sm2.is_permitted(ADD_DSRC, sm2.CREATE, user_id=user,
                                auth_key=auth_key, phrase=phrase):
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
