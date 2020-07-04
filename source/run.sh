#!/bin/bash

# This script runs the flask project

#source ./bin/activate

export FLASK_APP=source
export FLASK_ENV=development

FLASK_APP=api_endpoints flask run --host=127.0.0.1 --port=8000

