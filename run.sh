#!/bin/bash

# This script runs the flask project

export FLASK_ENV=development
export API_DATA="data/APIs.json"
export AQL_DIR="queries"
export CSS_DIR="frontend"
export PROJ_DIR=$PWD
export USER_DB_FILE="user_auth/user_staging.db"
export DEBUG=1
export LOG_TO_STDERR=1
export PORT=8000
export NO_INACT_APIS=False
APIMM_HOST=${APIMM_HOST:-"127.0.0.1"}

FLASK_APP=source.api_endpoints flask run --host=$APIMM_HOST --port=$PORT
