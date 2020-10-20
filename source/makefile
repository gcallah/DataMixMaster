export API_DATA = ../data/APIs.json
export JOIN_SPECS_DIR = ../join_specs
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find . -name \*.py)

FORCE:

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

pytests: FORCE
	pytest --verbose --cov=source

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
