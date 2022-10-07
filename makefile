# Copyright 2020 API MixMaster LLC. All rights reserved.
include common.mk

DASH_OUT_DIR ?= $(DASH_DIR)/$(WHICH_DASH)
REACT_STATIC_DIR ?= $(DASH_OUT_DIR)/static/react
# "nightly" should be removed from target name:
nightly_sfa_build: sfa_data

sfa_data: FORCE
	git submodule init koukou_frontend
	git submodule update koukou_frontend
	BUILD_VARIANT='sfa' make web_build
	cd $(SCRIPTS_DIR); make sfa_data
	cd $(SFA_DIR); make all_local

africa_data:
	BUILD_VARIANT='africa' make web_build
	cd $(SCRIPTS_DIR); make africa_data
	cd $(AFRICA_DIR); make all_local

react_demo_data:
	BUILD_VARIANT='react_demo' make web_build
	cd $(SCRIPTS_DIR); make react_demo_data
	cd $(REACT_DEMO_DIR); make all_local

web_build:
	rm -rf $(REACT_STATIC_DIR)
	mkdir -p $(REACT_STATIC_DIR)
	cd koukou_frontend; PUBLIC_URL='/static/react' INDEX_OUT_DIR=$(DASH_OUT_DIR)/query_interface.html BUILD_OUT_DIR=$(REACT_STATIC_DIR) make build

user_report: FORCE
	cd $(REPORTS_DIR); make user_report

$(PTML_DIR)/%.ptml: $(MD_DIR)/%.md
	$(PANDOC) -t html5 <$< >$@

ptml: $(PTMLFILES)

# we MIGHT need sfa_data dependency: test on next guinea pig
dev_env:  # sfa_data
	git submodule init
	git submodule update
	pip3 install --upgrade pip
	pip3 install --user -r $(REQ_DIR)/requirements-dev.txt

dev_container: Dockerfile  $(REQ_DIR)/requirements-dev.txt
	docker build -t apimm-dev $(PROJ_DIR)

all_tests: FORCE
	cd $(AQL_DIR); make tests
	cd $(API_SERVER_DIR); make tests
	cd $(DATA_DIR); make tests
	cd $(DSRC_DIR); make tests
	cd $(DASH_DIR); make tests
	cd $(USER_AUTH_DIR); make tests
	cd $(LIB_DIR); make tests
	cd $(CONV_DIR); make tests
	cd $(REPORT_DIR); make tests
	cd $(SUBSCRIPTION_DIR); make tests

tests: FORCE
	echo "Run make all_tests from top level dir."

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pydoc3 -f --html -o $(DOCS_DIR) -c show_source_code=False --skip-errors $(AQL_DIR) $(API_SERVER_DIR) $(LIB_DIR) $(SCRIPTS_DIR)

staging: all_tests
	-git commit -a
	git push origin staging

db_bkup:
	cd $(DATA_DIR); ./bkup.sh

db_local_restore:
	cd $(DATA_DIR); ./restore.sh

create_heroku: FORCE
	heroku login
	heroku git:remote -a $(HEROKU_APP)
	# set up heroku env vars:
	heroku config:set KOUKOU_HOME="/app"
