"""
Geographical endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import fields, Namespace, Resource

import pymongo as pm

import werkzeug.exceptions as wz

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


# This is a sample: other fields are possible.
# We do not validate against this model.
NEW_DS_FLDS = api.model('AddNewDataSource', {
    "user": fields.String,
    "auth_key": fields.String,
    "name": fields.String,
    "cat_code": fields.String,
    "freq": fields.String,
    "domain": fields.String,
    "descr": fields.String,
    "creator": fields.String,
    "cite": fields.String,
})


@api.route(f'/{CREATE}/<source>')
class AddNewDataSource(Resource):
    """
    Add a new data source to the db.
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
        new_dsrc = None
        jdata = request.json
        try:
            new_dsrc = adder.from_dict(source, jdata)
            print(f'{new_dsrc=}')
        except Exception as err:
            raise wz.NotAcceptable(f'Data source initialization error: {err=}')
        try:
            ret = new_dsrc.to_db(pass_phrase=jdata.get(PASS_PHRASE, ''),
                                 user=jdata.get(USER, ''))
            if ret is None:
                print('Raising error cause ret is None')
                raise wz.NotAcceptable(f'Data for {source} was not accepted.')
        except ValueError as e:
            raise wz.NotAcceptable(str(e))
        except pm.errors.DuplicateKeyError:
            raise wz.NotAcceptable('Trying to create duplicate datasource.')
        # must write code to refresh memory!
        # aqry.add(new_dsrc.to_json())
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
