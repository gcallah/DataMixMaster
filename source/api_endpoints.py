import logging
import requests
import os
import json

from flask import Flask, render_template
from flask_cors import CORS
from flask_restplus import Resource, Api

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
    def load(self):
        file = open(api_data, "r")
        return json.loads(file.read())["apis_database"]

    def get(self):
        try:
            apis_db = self.load()
        except FileNotFoundError:  # noqa: F821
            return {"Error": "API file not found"}

        resp = []
        for api in apis_db:
            resp.append(api)
        return resp


@api.route('/FRED')
class FRED(Resource):
    def __init__(self):
        self.api_key = "3215079bb8ced64bcc0c39eb380c8530"
        self.root_url = "https://api.stlouisfed.org/fred/"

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
