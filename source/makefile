# Copyright © 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

# typically, we initiate our makefile commands from the base project directory
# that makefile may trigger this makefile, and so we need to readjust certain
# paths defined as env vars.
export API_DATA = ../data/APIs.json
export AQL_DIR = ../queries
export SOURCE_DIR = ../source
export CSS_DIR = ../static/css

pytests: FORCE
	export PYTHONPATH="../:$(PYTHONPATH)"; pytest --verbose --cov-config=.coveragerc --cov=source

tests: lint pytests

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	pytest tests/test_$*.py
