#!/bin/sh

export PROJ_DIR=${KOUKOU_HOME}
export PYTHONPATH=${PYTHONPATH:-$PROJ_DIR}
export DATA_DIR="$PROJ_DIR/data"
export API_DATA="$DATA_DIR/APIs.json"
export AQL_DIR="$PROJ_DIR/queries"
export PROC_REQ_DIR="$PROJ_DIR/api_server"
export CSS_DIR="/static/css"
export DASH_DIR="$PROJ_DIR/dashboards"
export REACT_DEMO_DIR="$DASH_DIR/react_demo"
export SCRIPTS_DIR="$DASH_DIR/scripts"
export HTML_TEMPLATES="$REACT_DEMO_DIR/templates"

python3 main.py
