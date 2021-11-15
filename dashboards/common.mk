# common makefile for data dashboards

UTILS_DIR = $(KOUKOU_HOME)/utils
CLIENT_DIR = $(KOUKOU_HOME)/dashboards
PTML_DIR = html_src

HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/html_src\///')

FORCE:

local: $(HTMLFILES) $(INCS)

%.html: $(PTML_DIR)/%.ptml $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $<
	$(UTILS_DIR)/html_include.awk <$< >$@

