# Copyright © 2020 API MixMaster LLC. All rights reserved.
# Need to export as ENV var
export AQL_DIR = ./aql
export SOURCE_DIR = ./source
export LIB_DIR = ./common
export DOCS_DIR = ./docs
export HTML_DOCS_DIR = $(DOCS_DIR)/source
export TEST_DATA = test_data
export HTML_DIR = ./source/template
export DOCKER_DIR = ./docker
export REQ_DIR = ./requirements
export SCRIPTS_DIR = ./scripts
export TEMPLATE_DIR = ./sfa/templates
export MD_DIR = md
export UTILS_DIR = utils
export PANDOC = pandoc
PTML_DIR = html_src
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find source -name \*.py)

INCS = $(TEMPLATE_DIR)/head.txt $(TEMPLATE_DIR)/logo.txt $(TEMPLATE_DIR)/menu.txt
HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/$(PTML_DIR)\///')
PTMLFILES = $(shell ls $(MD_DIR)/*.md | sed -e 's/.md/.ptml/' | sed -e 's/$(MD_DIR)/$(PTML_DIR)/')

FORCE:

%.html: $(PTML_DIR)/%.ptml $(PTMLFILES) $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $<
	$(UTILS_DIR)/html_include.awk <$< >$@
	git add $@

local: $(HTMLFILES) $(INCS)

$(PTML_DIR)/%.ptml: $(MD_DIR)/%.md
	$(PANDOC) -t html5 <$< >$@

ptml: $(PTMLFILES)

dev_env: FORCE
	pip3 install -r $(REQ_DIR)/dev.txt

dev_container: Dockerfile  $(REQ_DIR)/dev.txt
	docker build -t apimm-dev .

tests: $(PYTHONFILES)
	cd $(SOURCE_DIR); make tests
	cd $(LIB_DIR); make tests
	cd $(SCRIPTS_DIR); make tests
	cd $(AQL_DIR); make tests

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pdoc3 --force --html --output-dir $(DOCS_DIR) --config show_source_code=False $(SOURCE_DIR)

prod: $(INCS) tests docs
	-git commit -a
	git pull origin master
	git push origin master
