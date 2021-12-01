#!/bin/sh

export OUT_DIR=${OUT_DIR}
export SFA_SCRIPTS_DIR=$DASH_DIR/scripts/sfa2

python3 "$SFA_SCRIPTS_DIR/covid_unemp.py" "$DATA_DIR/states.csv"
