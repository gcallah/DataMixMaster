#!/bin/bash

# This script runs the flask project

#source ./bin/activate

export FLASK_ENV=development
export API_DATA="data/apis.json"

FLASK_APP=source.api_endpoints flask run --host=127.0.0.1 --port=8000

