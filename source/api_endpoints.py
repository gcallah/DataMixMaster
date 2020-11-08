# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module contains all of our endpoints, and their documentation.
"""
import os
import subprocess

from http.client import (
    NOT_FOUND, FORBIDDEN, INTERNAL_SERVER_ERROR, BAD_REQUEST
)
from pathlib import Path

from flask import Flask, render_template, request, Response, make_response
from flask_cors import CORS
from flask_restx import Resource, Api, fields
from werkzeug.routing import Rule

from source.api import load_db
from source.converters.converters import convert
from source.data_set import DataSet

from source.exceptions import (
    APINotFoundException, DTypeMismatchError, STypeMismatchError,
    InactiveAPIException, APIConfigurationException,
    UnknownDataSetFormatException, JoinSpecificationException,
    FetchDataRequestException
)

app = Flask(__name__)
app.config['ERROR_404_HELP'] = False

CORS(app)
app_api = Api(app)

DEF_PORT = 8000
LOCAL_HOST = "127.0.0.1"

ENDPOINT_STR = "Available endpoints"
SOURCE_DIR = os.getenv("SOURCE_DIR", default=".")


@app_api.route('/hello')
class Hello(Resource):
    """
    A simple endpoint to ping and see if the server is running.
    """
    def get(self):
        """
        Responds with {"message": "Hello, World!"}
        """
        return {"message": "Hello, World!"}


@app_api.route('/endpoints')
class Endpoints(Resource):
    """
    This endpoint lists all of our endpoints.
    """

    def get(self):
        """
        List our endpoints and their documentation.
        """
        invalid_rules = [
            "/",
            "/swagger.json",
            "/swaggerui/<path:filename>",
            "/static/<path:filename>"
        ]

        rules = list(rule for rule in app.url_map.iter_rules())
        rules = filter(lambda r: r.rule not in invalid_rules, rules)

        endpoints = dict()
        for rule in rules:
            endpoints[rule.rule] = self._rule_docs(rule)

        return {ENDPOINT_STR: endpoints}

    @staticmethod
    def _rule_docs(rule: Rule):
        """
        For the given rule, assemble all supported HTTP methods and their
        documentation.
        """
        rule_class = app.view_functions[rule.endpoint].view_class
        methods = list(app.view_functions[rule.endpoint].methods)
        methods = map(lambda x: x.lower(), methods)

        method_dict = {}
        for m in methods:
            rule_func = getattr(rule_class, m)
            doc = rule_func.__doc__.strip() if rule_func.__doc__ else None
            method_dict[m] = doc

        return method_dict


@app_api.route('/APIs')
class APIs(Resource):
    """
    This endpoint lists all available external APIs.
    """
    def get(self):
        """
        Responds with information on all active APIs.
        """
        try:
            apis = load_db()
            active_apis = {id_: api for id_, api in apis.items()
                           if api.get('active')}
            return active_apis
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}


@app_api.route('/API/<string:api_id>')
@app_api.doc(params={'fmt': '"json", "csv", or "html" (defaults to "json")',
                     'title': 'The title of the resulting DataSet'})
class API(Resource):
    """
    Our class to fetch an API and return it in our format.
    This serves as a simple "pass through" for external APIs.
    """
    def get(self, api_id):
        """
        Fetch an API and return it as JSON.
        """
        title = request.args.get('title')
        fmt = request.args.get('fmt', 'json')
        page = _true_str(request.args.get('page', 'true').lower())

        ds = DataSet.from_api_call(api_id)

        return _fmt_ds_resp(ds, fmt, page, title)


@app_api.route('/fetch_data')
class FetchData(Resource):
    """
    Fetch and format the data for one or more API keys.
    """

    def set_env(self, api_ids=None, spec_file_nm=None, spec_str=None):
        env = os.environ.copy()
        if api_ids is not None:
            env['API_IDS'] = str(api_ids)
        if spec_file_nm is not None:
            env['SPEC_FILE_NM'] = str(spec_file_nm)
        if spec_str is not None:
            env['SPEC_STR'] = spec_str
        return env

    @app_api.doc(params={'api_ids': 'Comma separated list of API ids to be '
                                    'called',
                         'fmt': '"json", "csv" or "html" (defaults to "json")',
                         'page': 'whether we return full html page or just '
                                 'table (applies only where fmt=html)',
                         'spec': 'the name of the join spec yaml file',
                         'title': 'The title of the resulting DataSet'})
    def get(self):
        """
        Fetch and format the data for one or more API keys.
        """
        api_ids = request.args.get('api_ids')
        spec_file_nm = request.args.get('spec')
        fmt = request.args.get('fmt', 'json')
        title = request.args.get('title')
        page = _true_str(request.args.get('page', 'true').lower())
        source_dir = Path(SOURCE_DIR)
        env = self.set_env(api_ids=api_ids, spec_file_nm=spec_file_nm)
        result = subprocess.run([source_dir / 'proc_req.py'],
                                stdout=subprocess.PIPE,
                                env=env,
                                text=True)

        print(f'stdout: {result.stdout}')
        print(f'stderr: {result.stderr}')

        ds_json = result.stdout
        ds = DataSet.from_json(ds_json)

        return _fmt_ds_resp(ds, fmt, page, title)

    @app_api.expect(app_api.model('Resource', {
        'spec': fields.String,
        'fmt': fields.String,
        'page': fields.String,
        'title': fields.String
    }))
    def post(self):
        """
        Fetch and format the data for one or more API keys.
        """
        fmt = request.json.get('fmt', 'json')
        title = request.json.get('title')
        spec_str = request.json.get('spec')
        page = _true_str(request.args.get('page', 'true').lower())
        env = self.set_env(spec_str=spec_str)
        source_dir = Path(SOURCE_DIR)
        result = subprocess.run([source_dir / 'proc_req.py'],
                                stdout=subprocess.PIPE,
                                env=env,
                                text=True)

        ds_json_str = result.stdout
        ds = DataSet.from_json(ds_json_str)

        return _fmt_ds_resp(ds, fmt, page, title)


@app_api.route('/Home')
class Home(Resource):
    """
    This gets us our home page.
    """
    def get(self):
        """
        Responds with our home page.
        """
        return render_template('index.html')


def _fmt_ds_resp(ds: DataSet,
                 fmt: str,
                 page: bool,
                 title: str = None) -> Response:
    """
    Returns DataSet in Flask Response according to the prescribed format.
    """
    if title is not None:
        ds.name = title

    f_ds = convert(ds=ds,
                   fmt=fmt,
                   page=page)

    resp = make_response(f_ds)
    if fmt == 'json':
        return resp

    elif fmt == 'csv':
        resp.mimetype = 'text/csv'
        resp.headers['Content-Disposition'] = \
            f'attachment; filename={ds.name}.csv'
        return resp

    elif fmt == 'html':
        resp.mimetype = 'text/html'
        return resp

    else:
        raise UnknownDataSetFormatException(f"Unknown DataSet format: {fmt}")


def _true_str(s: str):
    return s.lower() == 'true'


@app_api.errorhandler(APINotFoundException)
def _handle_api_not_found(error):
    return {'message': error.message}, NOT_FOUND


@app_api.errorhandler(DTypeMismatchError)
def _handle_dtype_mismatch(error):
    return {'message': error.message}, FORBIDDEN


@app_api.errorhandler(STypeMismatchError)
def _handle_stype_mismatch(error):
    return {'message': error.message}, FORBIDDEN


@app_api.errorhandler(InactiveAPIException)
def _handle_inactive_api_exception(error):
    return {'message': error.message}, FORBIDDEN


@app_api.errorhandler(UnknownDataSetFormatException)
def _handle_unknown_data_set_format(error):
    return {'message': error.message}, BAD_REQUEST


@app_api.errorhandler(APIConfigurationException)
def _handle_insufficient_api_configuration_excpetion(error):
    return {'message': error.message}, INTERNAL_SERVER_ERROR


@app_api.errorhandler(JoinSpecificationException)
def _handle_join_specification_exception(error):
    return {'message': error.message}, INTERNAL_SERVER_ERROR


@app_api.errorhandler(FetchDataRequestException)
def _handle_fetch_data_request_exception(error):
    return {'message': error.message}, BAD_REQUEST


if __name__ == "__main__":
    print("Warning: you should use api.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, debug=True)
