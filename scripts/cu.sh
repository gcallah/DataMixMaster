#!/bin/sh

export PROJ_DIR=${PROJ_DIR:-"/home/sfadashboard/APIMixMaster"}

python3 "$PROJ_DIR/scripts/covid_unemp.py"
