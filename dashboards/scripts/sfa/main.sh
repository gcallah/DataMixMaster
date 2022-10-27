#!/bin/sh

export PROJ_DIR=${KOUKOU_HOME:-"/home/sfadashboard/APIMixMaster"}
export PYTHONPATH=${PYTHONPATH:-$PROJ_DIR}
export DATA_DIR="$PROJ_DIR/data"
export API_DATA="$DATA_DIR/APIs.json"
export AQL_DIR="$PROJ_DIR/queries"
export PROC_REQ_DIR="$PROJ_DIR/api_server"
export CSS_DIR="/static/css"
export HTML_TEMPLATES="$PROJ_DIR/sfa/templates"
export DASH_DIR="$PROJ_DIR/dashboards"
export OUT_DIR="$DASH_DIR/sfa"
export SCRIPTS_DIR="$DASH_DIR/scripts"
export HTML_TEMPLATES="$OUT_DIR/templates"

python3 main.py
