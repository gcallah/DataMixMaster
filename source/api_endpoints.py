# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module contains all of our endpoints, and their documentation.
"""
import os
import logging

from pathlib import Path

from flask import Flask, render_template, request, make_response
from flask_cors import CORS
from flask_restx import Resource, Api, fields
from werkzeug.routing import Rule

from source.api import load_db

from source.exceptions import ExceptionWithCodeAndMsg
from source.req_handler import handle_fetch_req

app = Flask(__name__)
app.config['ERROR_404_HELP'] = False

CORS(app)
app_api = Api(app)

DEF_PORT = 8000
LOCAL_HOST = '127.0.0.1'

ENDPOINT_STR = "Available endpoints"
SOURCE_DIR = os.getenv('SOURCE_DIR', default=Path(__file__).parent.absolute())
PROJ_DIR = os.getenv('PROJ_DIR', default='')
SFA_DIR = 'sfa'

logger = logging.getLogger(__name__)


@app_api.route(f'/{SFA_DIR}')
@app_api.route(f'/{SFA_DIR}/<string:page>')
@app_api.route(f'/{SFA_DIR}/<string:sub_dir>/<string:page>')
class SFAHome(Resource):
    """
    Our class for handling static web pages served from our flaskrestx server.
    """
    def get(self, sub_dir=None, page=None):
        """
        Return a page from the sfa dashboard
        """
        if not page:
            page = 'index.html'

        if sub_dir:
            sfa_page = Path(PROJ_DIR) / SFA_DIR / sub_dir / page
        else:
            sfa_page = Path(PROJ_DIR) / SFA_DIR / page

        print("In SFAHome; trying to retrieve:", sfa_page)
        return make_response(sfa_page.read_text())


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


@app_api.route('/fetch_data')
class FetchData(Resource):
    """
    Fetch and format the data for one or more API keys.
    """
    @app_api.doc(params={'api_ids': 'Comma separated list of API ids to be '
                                    'called',
                         'fmt': '"json", "csv" or "html" (defaults to "json")',
                         'page': 'whether we return full html page or just '
                                 'table (applies only where fmt=html)',
                         'spec_file_nm': 'the name of the join spec yaml file',
                         'title': 'The title of the resulting DataSet'})
    def get(self):
        """
        Fetch and format the data for one or more API keys.
        """
        return handle_fetch_req(request)

    @app_api.expect(app_api.model('Resource', {
        'spec_str': fields.String,
        'fmt': fields.String,
        'page': fields.String,
        'title': fields.String
    }))
    def post(self):
        """
        Fetch and format the data for one or more API keys.
        """
        return handle_fetch_req(request)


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


@app_api.errorhandler(ExceptionWithCodeAndMsg)
def _handle_exception_with_code_and_msg(error):
    return {'message': error.message}, int(error.http_code)


if __name__ == "__main__":
    print("Warning: you should use api.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, debug=True)
