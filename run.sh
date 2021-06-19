#!/bin/bash

# This script runs the flask project

#source ./bin/activate

export FLASK_ENV=development
export API_DATA="data/APIs.json"
export AQL_DIR="queries"
export CSS_DIR="frontend"
export PROJ_DIR=$PWD
export USER_DB_FILE="user_auth/user_staging.db"
APIMM_HOST=${APIMM_HOST:-"127.0.0.1"}

FLASK_APP=source.api_endpoints flask run --host=$APIMM_HOST --port=8000
