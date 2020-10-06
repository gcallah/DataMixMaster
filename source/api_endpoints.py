from flask import Flask, render_template, request
from flask_cors import CORS
from flask_restx import Resource, Api

from source.api import call, load_db, APINotFoundException
from source.data_set import DataSet
from source.join import Join

app = Flask(__name__)
app.config['ERROR_404_HELP'] = False

CORS(app)
app_api = Api(app)

DEF_PORT = 8000
LOCAL_HOST = "127.0.0.1"

ENDPOINT_STR = "Available endpoints"

OK = 200
NOT_FOUND = 404


# a simple page that says hello
@app_api.route('/hello')
class Hello(Resource):
    def get(self):
        return "Hello, World!"


# write an endpoint to get all endpoints:
@app_api.route('/endpoints')
class Endpoint(Resource):
    def get(self):
        """
        List our endpoints.
        """
        ep = sorted(rule.rule for rule in app_api.app.url_map.iter_rules())
        return {ENDPOINT_STR: ep}


# write an endpoint to list all APIs available:
@app_api.route('/APIs')
class APIs(Resource):
    def get(self):
        try:
            return load_db()
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}


@app_api.route('/API/<int:api_id>')
class API(Resource):
    """
    Our class to fetch an API and return it in our format.
    """
    def get(self, api_id):
        """
        Fetch an API and return it as JSON.
        """
        api, resp = call(api_id)

        return DataSet.from_api_resp(api, resp).to_json(), OK


@app_api.route('/simplejoin')
class SimpleJoin(Resource):
    """
    Join two APIs on a key.
    """
    def get(self):
        api1_id = request.args.get('api1_id')
        api1, resp1 = call(api1_id)
        ds1 = DataSet.from_api_resp(api1, resp1)

        api2_id = request.args.get('api2_id')
        api2, resp2 = call(api2_id)
        ds2 = DataSet.from_api_resp(api2, resp2)

        joined_ds = Join.simple_join(ds1, ds2)
        return joined_ds.to_json()


@app_api.route('/Home')
class Home(Resource):
    def get(self):
        return render_template('index.html')


@app_api.errorhandler(APINotFoundException)
def handle_api_not_found(error):
    return {'message': error.message}, NOT_FOUND


if __name__ == "__main__":
    print("Warning: you should use api.sh to run the server.")
    app.run(host=LOCAL_HOST, port=DEF_PORT, debug=True)
