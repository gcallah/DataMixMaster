#!/bin/sh

export PROJ_DIR=${KOUKOU_HOME:-"/home/sfadashboard/APIMixMaster"}
export PYTHONPATH=${PYTHONPATH:-$PROJ_DIR}
export DATA_DIR="$PROJ_DIR/data"
export API_DATA="$DATA_DIR/APIs.json"
export AQL_DIR="$PROJ_DIR/queries"
export SOURCE_DIR="$PROJ_DIR/source"
export CSS_DIR="/static/css"
export HTML_TEMPLATES="$PROJ_DIR/sfa/templates"
export DASH_DIR="$PROJ_DIR/dashboards"
export AFRICA_DIR="$DASH_DIR/africa"
export SCRIPTS_DIR="$PROJ_DIR/scripts"

python3 main.py