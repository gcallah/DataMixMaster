# Copyright © 2021 API MixMaster LLC. All rights reserved.
include ../../common.mk

export TEMPLATE_DIR = ../templates
PTML_DIR = html_src
UTILS_DIR = ../../utils

INCS = $(TEMPLATE_DIR)/*

HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/html_src\///')

FORCE:

local: $(HTMLFILES) $(INCS)

%.html: $(PTML_DIR)/%.ptml $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $<
	$(UTILS_DIR)/html_include.awk <$< >$@
	git add $@

clean:
	touch $(PTML_DIR)/*.ptml; make local
