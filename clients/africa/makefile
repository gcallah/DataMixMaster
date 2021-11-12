# Copyright 2020 API MixMaster LLC. All rights reserved.
UTILS_DIR = $(KOUKOU_HOME)/utils
AFRICA_DIR = $(KOUKOU_HOME)/clients/africa
INCS = $(TEMPLATE_DIR)/*.txt
export TEMPLATE_DIR = $(AFRICA_DIR)/templates
PTML_DIR = html_src

HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/html_src\///')

all_local: $(HTMLFILES) $(INCS)
	make local

clean:
	touch $(PTML_DIR)/*.ptml; make local

FORCE:

local: $(HTMLFILES) $(INCS)

%.html: $(PTML_DIR)/%.ptml $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $<
	$(UTILS_DIR)/html_include.awk <$< >$@

clean:
	touch $(PTML_DIR)/*.ptml; make local