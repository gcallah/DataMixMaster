# Copyright © 2020 API MixMaster LLC. All rights reserved.

export PROJ_DIR = ..
export PYTHONPATH = $(PROJ_DIR)
export DATA_DIR = $(PROJ_DIR)/data
export HTML_TEMPLATES = $(PROJ_DIR)/frontend/templates
export SCRIPTS_DIR = .
export SOURCE_DIR = $(PROJ_DIR)/source
export AQL_DIR = $(PROJ_DIR)/queries

FORCE:

tests: FORCE
	pytest --verbose --cov-config=.coveragerc --cov=scripts

sfa_data:
	python3 sfa_main.py
