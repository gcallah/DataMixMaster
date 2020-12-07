#!/bin/sh

export PROJ_DIR="$(dirname "$PWD")"
python3 covid_unemp.py test_states.csv
