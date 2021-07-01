# Copyright 2020 API MixMaster LLC. All rights reserved.
include common.mk

PTML_DIR = html_src

HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/html_src\///')

all_local: $(HTMLFILES) $(INCS)
	cd state_level; make local
	cd nl_mm; make local
	cd nl_rtn; make local

clean:
	touch $(PTML_DIR)/*.ptml; make local
