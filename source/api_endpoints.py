import logging
import requests
import os
import json

from flask import Flask, render_template
from flask_cors import CORS
from flask_restx import Resource, Api

from source.db import load_api_data

app = Flask(__name__)
CORS(app)
api = Api(app)
api_data = os.getenv("API_DATA")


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
            apis_db = load_api_data()
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}

        resp = []
        for api in apis_db:
            resp.append(api)
        return resp


# base class for all external apis
class ExternalResource(Resource):
    def __init__(self, api):
        super().__init__(api)

        apis_db = load_api_data()
        api = [api for api in apis_db if self.name_matches(api)][0]

        self.root_url = api['url']
        self.api_key = api['api_key']

    def name_matches(self, api):
        return api['name'] == type(self).__name__


@api.route('/FRED')
class FRED(ExternalResource):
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
