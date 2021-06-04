# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = source
include ../common.mk

export PROJ_DIR = ..
export PYTHONPATH = $(PROJ_DIR)
export SOURCE_DIR = $(PROJ_DIR)/source

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	pytest tests/test_$*.py
