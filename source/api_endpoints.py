from flask import Flask, render_template
from flask_cors import CORS
from flask_restx import Resource, Api

from source.api import call, load_db

app = Flask(__name__)
CORS(app)
api = Api(app)


ENDPOINT_STR = "Available endpoints"


# a simple page that says hello
@api.route('/hello')
class Hello(Resource):
    def get(self):
        return "Hello, World!"


# write an endpoint to get all endpoints:
@api.route('/endpoints')
class Endpoint(Resource):
    def get(self):
        """
        List our endpoints.
        """
        endpoints = sorted(rule.rule for rule in api.app.url_map.iter_rules())
        return {ENDPOINT_STR: endpoints}


# write an endpoint to list all APIs available:
@api.route('/APIs')
class APIs(Resource):
    def get(self):
        try:
            return load_db()
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}


@api.route('/API/<int:api_id>')
class API(Resource):
    """
    Our class to fetch an API and return it in our format.
    """
    def get(self, api_id):
        """
        This should do:
            1. fetch api into DataSet
            2. return DataSet.to_json()
        """
        return call(api_id)


@api.route('/Home')
class Home(Resource):
    def get(self):
        return render_template('index.html')


if __name__ == "__main__":
    # logging.warning("Warning: you should use api.sh to run the server.")
    app.run(host="127.0.0.1", port=8000, debug=True)
