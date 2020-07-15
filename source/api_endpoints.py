import logging
import requests

from flask import Flask, render_template
from flask_cors import CORS
from flask_restx import Resource, Api

from source.db import load_all, select_one

app = Flask(__name__)
CORS(app)
api = Api(app)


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
        return {"Available endpoints": endpoints}


# write an endpoint to list all APIs available:
@api.route('/APIs')
class APIs(Resource):
    def get(self):
        try:
            apis_db = load_all()
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}

        resp = []
        for api in apis_db:
            resp.append(api)
        return resp


# base class for all external apis
class ExternalAPI(Resource):
    def __init__(self, api):
        super().__init__(api)

        api_config = select_one(self)

        self.root_url = api_config['url']
        self.api_key = api_config['api_key']


@api.route('/FRED')
class FRED(ExternalAPI):
    def get(self):
        url = f"{self.root_url}series?series_id=UNRATE&api_key={self.api_key}"
        url += "&file_type=json"
        req = requests.get(url)
        return {"JSON": req.json()}


@api.route('/Home')
class Home(Resource):
    def get(self):
        return render_template('index.html')


if __name__ == "__main__":
    logging.warning("Warning: you should use api.sh to run the server.")
    app.run(host="127.0.0.1", port=8000, debug=True)
