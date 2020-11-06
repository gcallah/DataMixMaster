#!/bin/bash

# This script runs the flask project

#source ./bin/activate

export FLASK_ENV=development
export API_DATA="data/APIs.json"
export JOIN_SPECS_DIR="join_specs"
export SOURCE_DIR="source"
export CONV_DIR="${SOURCE_DIR}/converters"
APIMM_HOST=${APIMM_HOST:-"127.0.0.1"}

FLASK_APP=source.api_endpoints flask run --host=$APIMM_HOST --port=8000

