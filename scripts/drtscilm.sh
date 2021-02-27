#!/bin/sh

export OUTPUT_DIR=${OUTPUT_DIR:-"$PROJ_DIR/sfa/nl_mm/"}

python3 "$PROJ_DIR/scripts/drtscilm.py"
