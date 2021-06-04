# Copyright © 2020 API MixMaster LLC. All rights reserved.
# Need to export as ENV var
export PROJ_DIR = .
export AQL_DIR = $(PROJ_DIR)/aql
export SOURCE_DIR = $(PROJ_DIR)/source
export SFA_DIR = $(PROJ_DIR)/sfa
export LIB_DIR = $(PROJ_DIR)/common
export DOCS_DIR = $(PROJ_DIR)/docs
export HTML_DOCS_DIR = $(DOCS_DIR)/source
export TEST_DATA = test_data
export REQ_DIR = $(PROJ_DIR)
export SCRIPTS_DIR = $(PROJ_DIR)/scripts
export TEMPLATE_DIR = $(PROJ_DIR)/templates
export MD_DIR = $(PROJ_DIR)/md
export UTILS_DIR = $(PROJ_DIR)/utils
export PANDOC = pandoc
HEROKU_APP = kou-kou-api
PTML_DIR = html_src
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find . -name \*.py)

INCS = $(TEMPLATE_DIR)/head.txt $(TEMPLATE_DIR)/logo.txt $(TEMPLATE_DIR)/menu.txt
HTMLFILES = $(shell ls $(PTML_DIR)/*.ptml | sed -e 's/.ptml/.html/' | sed -e 's/$(PTML_DIR)\///')
PTMLFILES = $(shell ls $(MD_DIR)/*.md | sed -e 's/.md/.ptml/' | sed -e 's/$(MD_DIR)/$(PTML_DIR)/')

FORCE:

%.html: $(PTML_DIR)/%.ptml $(PTMLFILES) $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $<
	$(UTILS_DIR)/html_include.awk <$< >$@
	git add $@

nightly_sfa_build: sfa_data local

sfa_data: FORCE
	cd $(SCRIPTS_DIR); make sfa_data
	cd $(SFA_DIR); make local

local: $(HTMLFILES) $(INCS)

$(PTML_DIR)/%.ptml: $(MD_DIR)/%.md
	$(PANDOC) -t html5 <$< >$@

ptml: $(PTMLFILES)

dev_env: FORCE
	pip3 install --user -r $(REQ_DIR)/requirements-dev.txt

dev_container: Dockerfile  $(REQ_DIR)/requirements-dev.txt
	docker build -t apimm-dev $(PROJ_DIR)

tests: $(PYTHONFILES)
	cd $(AQL_DIR); make tests
	cd $(SOURCE_DIR); make tests
	cd $(LIB_DIR); make tests
	cd $(SCRIPTS_DIR); make tests

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pdoc3 -f --html -o $(DOCS_DIR) -c show_source_code=False --skip-errors $(AQL_DIR) $(SOURCE_DIR) $(LIB_DIR) $(SCRIPTS_DIR)

staging: $(INCS) tests docs
	-git commit -a
	git push origin staging

heroku:
	git push heroku master

create_heroku: FORCE
	heroku login
	heroku git:remote -a $(HEROKU_APP)
	# set up heroku env vars:
	heroku config:set API_DATA="data/APIs.json"
	heroku config:set AQL_DIR="queries"
	heroku config:set CSS_DIR="frontend"
	heroku config:set PROJ_DIR="/app"
