#!/bin/sh

if [ -z "$1" ]; then
    echo "Usage: hmda.sh [state csv]."
    exit 1
fi

export OUTPUT_DIR=${OUTPUT_DIR:-"$PROJ_DIR/sfa/state_level/hmda"}

python3 "$PROJ_DIR/scripts/sfa/hmda.py" "$DATA_DIR/$1"
