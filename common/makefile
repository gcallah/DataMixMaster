# Copyright © 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

FORCE:

pytests: FORCE

tests: pytests lint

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
