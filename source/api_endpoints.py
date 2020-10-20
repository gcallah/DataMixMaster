"""
This module contains all of our endpoints, and their documentation.
"""
from http.client import OK, NOT_FOUND, FORBIDDEN, INTERNAL_SERVER_ERROR,\
    BAD_REQUEST

from flask import Flask, render_template, request, Response
from flask_cors import CORS
from flask_restx import Resource, Api
from werkzeug.routing import Rule

from source.api import load_db
from source.data_set import DataSet
from source.join import join

from source.exceptions import (
    APINotFoundException, DTypeMismatchError, STypeMismatchError,
    InactiveAPIException, APIConfigurationException,
    UnknownDataSetFormatException, JoinSpecificationException,
    JoinRequestException
)
from source.spec import add_apis_to_spec, get_spec_from_file

app = Flask(__name__)
app.config['ERROR_404_HELP'] = False

CORS(app)
app_api = Api(app)

DEF_PORT = 8000
LOCAL_HOST = "127.0.0.1"

ENDPOINT_STR = "Available endpoints"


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


@app_api.route('/API/<int:api_id>')
@app_api.doc(params={'fmt': '"json" or "csv" (defaults to "json")'})
class API(Resource):
    """
    Our class to fetch an API and return it in our format.
    This serves as a simple "pass through" for external APIs.
    """
    def get(self, api_id):
        """
        Fetch an API and return it as JSON.
        """
        ds = DataSet.from_api_call(api_id)

        fmt = request.args.get('fmt', 'json')
        if fmt == 'json':
            return ds.to_json(), OK

        elif fmt == 'csv':
            resp = Response(ds.to_csv(), OK, mimetype='text/csv')
            resp.headers['Content-Disposition'] = \
                f'attachment; filename={ds.name}.csv'
            return resp

        else:
            return {"message": f"Unknown fmt: {fmt}"}, BAD_REQUEST


@app_api.route('/join')
class Join(Resource):
    """
    Join two APIs on a key.
    Simple join should return message if they can't be so joined.
    """

    @app_api.doc(params={'api1_id': 'An API ID', 'api2_id': 'Another API ID',
                         'fmt': '"json" or "csv" (defaults to "json")',
                         'spec': 'the name of the join spec yaml file'})
    def get(self):
        """
        Joins two APIs of like dtype and stype and returns the result.
        """
        spec_file_nm = request.args.get('spec')
        spec = get_spec_from_file(spec_file_nm)

        api1_id = request.args.get('api1_id')
        api2_id = request.args.get('api2_id')

        if api1_id and api2_id:
            spec = add_apis_to_spec(spec, api1_id, api2_id)
        elif (api1_id and not api2_id) or (not api1_id and api2_id):
            raise JoinRequestException(
                "Must provide either two api ids "
                "or both api ids need to be present "
                "in the join specification yaml.")

        joined_ds = join(spec)

        fmt = request.args.get('fmt', 'json')
        if fmt == 'json':
            return joined_ds.to_json(), OK

        elif fmt == 'csv':
            resp = Response(joined_ds.to_csv(), OK, mimetype='text/csv')
            resp.headers['Content-Disposition'] = \
                f'attachment; filename={joined_ds.name}.csv'
            return resp

        else:
            return {"message": f"Unknown fmt: {fmt}"}, BAD_REQUEST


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


@app_api.errorhandler(JoinRequestException)
def _handle_join_request_exception(error):
    return {'message': error.message}, BAD_REQUEST


if __name__ == "__main__":
    print("Warning: you should use api.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, debug=True)
