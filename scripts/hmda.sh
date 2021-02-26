#!/bin/sh

if [ -z "$1" ]; then
    echo "Usage: hmda.sh [state csv]."
    exit 1
fi

export PROJ_DIR=${PROJ_DIR:-"/home/sfadashboard/APIMixMaster"}
export PYTHONPATH=${PYTHONPATH:-$PROJ_DIR}
export DATA_DIR=${DATA_DIR:-"$PROJ_DIR/data"}
export API_DATA=${API_DATA:-"$DATA_DIR/APIs.json"}
export AQL_DIR=${AQL_DIR:-"$PROJ_DIR/queries"}
export SOURCE_DIR=${SOURCE_DIR:-"$PROJ_DIR/source"}
export OUTPUT_DIR=${OUTPUT_DIR:-"$PROJ_DIR/sfa/state_level/hmda"}
export CSS_DIR=${CSS_DIR:-"/static/css"}
export HTML_TEMPLATES=${HTML_TEMPLATES:-"$PROJ_DIR/sfa/templates"}
export SCRIPTS_DIR=${SCRIPTS_DIR:-"$PROJ_DIR/scripts"}

python3 "$PROJ_DIR/scripts/hmda.py" "$DATA_DIR/$1"
