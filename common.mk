# common make vars and targets:
PYLINT = flake8
PYLINTFLAGS = --exclude=__main__.py
PYTHONFILES = $(shell ls *.py)

FORCE:

tests: lint pytests

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

%.pylint:
	$(PYLINT) $(PYLINTFLAGS) $*.py

pytests: FORCE
	export PYTHONPATH="../:$(PYTHONPATH)"; pytest --verbose --cov-config=.coveragerc --cov=$(PKG)

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	nosetests tests.test_$* --nocapture

nocrud:
	-rm *~
	-rm *.log
	-rm *.out
	-rm .*swp
	-rm *.csv
	-rm $(TESTDIR)/*~
