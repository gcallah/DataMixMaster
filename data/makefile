# Copyright © 2021 API MixMaster LLC. All rights reserved.

PYLINT = flake8
PYLINTFLAGS = 
PYTHONFILES = $(shell find . -name \*.py)

FORCE:

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

pytests: FORCE
	export PYTHONPATH="../:$(PYTHONPATH)"; pytest --verbose --cov-config=.coveragerc --cov=data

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
