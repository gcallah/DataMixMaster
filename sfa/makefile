# Copyright © 2020 API MixMaster LLC. All rights reserved.

export TEMPLATE_DIR = templates
PTML_DIR = html_src
UTILS_DIR = ../utils

INCS = $(TEMPLATE_DIR)/*

HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/html_src\///')

FORCE:

local: $(HTMLFILES) $(INCS)
	cd state_level; make local
	cd nl_mm; make local
	cd nl_rtn; make local

%.html: $(PTML_DIR)/%.ptml $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $< 
	$(UTILS_DIR)/html_include.awk <$< >$@
	git add $@

nocrud:
	rm *~
	rm .*swp
	rm $(PTML_DIR)/*~
	rm $(PTML_DIR)/.*swp

clean:
	touch $(PTML_DIR)/*.ptml; make local
