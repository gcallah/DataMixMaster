#!/bin/bash

# This script runs the flask project

#source ./bin/activate

export FLASK_ENV=development
export API_DATA="data/APIs.json"
export AQL_QUERY_DIR="aql_queries"
export SOURCE_DIR="source"
export STATIC_DIR="static"
export CSS_DIR="${STATIC_DIR}/css"
export PROJ_DIR=$PWD
APIMM_HOST=${APIMM_HOST:-"127.0.0.1"}

FLASK_APP=source.api_endpoints flask run --host=$APIMM_HOST --port=8000
