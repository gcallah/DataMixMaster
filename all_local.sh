#!/bin/bash

# This script runs the API server.

export LOCAL_MONGO=1
export FLASK_ENV=development
export PROJ_DIR=$PWD
export USER_DB_FILE="user_auth/user_staging.db"
export DEBUG=1
export LOG_TO_STDERR=1
export HOST=127.0.0.1
export PORT=8000
export USE_INACT_APIS=True

FLASK_APP=api_server.api_endpoints flask run --host=$HOST --port=$PORT
