#!/bin/sh

if [ -z "$1" ]; then
    echo "Usage: covid_unemp.sh [state csv]."
    exit 1
fi

export OUTPUT_DIR=${OUTPUT_DIR:-"$PROJ_DIR/sfa/state_level/covid_unemp"}

python3 "$PROJ_DIR/scripts/sfa/covid_unemp.py" "$DATA_DIR/$1"
