# Copyright © 2020 API MixMaster LLC. All rights reserved.
export API_DATA = ../data/APIs.json
export JOIN_SPECS_DIR = ../join_specs
export SOURCE_DIR = ../source
export CONV_DIR = ../static/styles


PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find . -name \*.py)

FORCE:

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

pytests: FORCE
	pytest --verbose --cov-config=.coveragerc --cov=source

tests: pytests lint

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
