# Copyright © 2020 API MixMaster LLC. All rights reserved.

# typically, we initiate our makefile commands from the base project directory
# that makefile may trigger this makefile, and so we need to readjust certain
# paths defined as env vars.
export API_DATA = ../data/APIs.json
export JOIN_SPECS_DIR = ../join_specs
export SOURCE_DIR = ../source
export CSS_DIR = ../static/css

PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find . -name \*.py)

FORCE:

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

pytests: FORCE
	pytest --verbose --cov-config=.coveragerc --cov=source

tests: lint pytests

%.pylint:
	$(PYLINT) $(PYLINTFLAGS) $*.py

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	pytest tests/test_$*.py

nocrud:
	-rm *~
	-rm *.log
	-rm *.out
	-rm .*swp
	-rm *.csv
	-rm $(TESTDIR)/*~
