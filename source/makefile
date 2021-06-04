# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = source
include ../common.mk

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	pytest tests/test_$*.py
