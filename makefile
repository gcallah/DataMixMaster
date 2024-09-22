# Make sure you have KOUKOU_HOME set before running this.
include common.mk

user_report: FORCE
	cd $(REPORTS_DIR); make user_report

submod_setup:
	git submodule init
	git submodule update

dev_env: submod_setup
	pip3 install --upgrade pip
	pip3 install -r requirements-dev.txt
	sudo apt-get install pandoc
	echo "You need to set these env vars in your startup script"
	cat docs/env_vars_to_set.txt

dev_container: Dockerfile  $(REQ_DIR)/requirements-dev.txt
	docker build -t apimm-dev $(PROJ_DIR)

export HEADER = "************************************************************"
export MSG = "Running tests for:"
export FOOTER = $(HEADER)
all_tests: FORCE
	@echo "\n$(HEADER)\n$(MSG) $(AQL_DIR)\n$(FOOTER)\n"
	cd $(AQL_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(BIB_DIR)\n$(FOOTER)\n"
	cd $(BIB_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(CONV_DIR)\n$(FOOTER)\n"
	cd $(CONV_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(DATA_DIR)\n$(FOOTER)\n"
	cd $(DATA_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(DSRC_DIR)\n$(FOOTER)\n"
	cd $(DSRC_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(GLOSS_DIR)\n$(FOOTER)\n"
	cd $(GLOSS_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(HMDA_DIR)\n$(FOOTER)\n"
	cd $(HMDA_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(LIB_DIR)\n$(FOOTER)\n"
	cd $(LIB_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(REPORT_DIR)\n$(FOOTER)\n"
	cd $(REPORT_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(SERVER_DIR)\n$(FOOTER)\n"
	cd $(SERVER_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(SFA_DIR)\n$(FOOTER)\n"
	cd $(SFA_DIR); make tests
	@echo "\n$(HEADER)\n$(MSG) $(TEMPLATE_DIR)\n$(FOOTER)\n"
	cd $(TEMPLATE_DIR); make tests

tests: FORCE
	echo "Run make all_tests from top level dir."

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pydoc3 -f --html -o $(DOCS_DIR) -c show_source_code=False --skip-errors $(AQL_DIR) $(SERVER_DIR) $(LIB_DIR) $(SCRIPTS_DIR)

github:
	git submodule update
	-git commit -a
	git push origin master

new_sub_mod:
	cd journal; git pull origin main
	-git commit -a
	git push origin master

# GitHub Actions deploys the staging branch for us.
staging: all_tests github

# Prod we must deploy ourselves (for now).
prod_deploy: github
	./deploy.sh prod athenakoukou

# SFA we must deploy ourselves (for now).
sfa_deploy: github
	./deploy.sh sfa SFAKnowledgeHub

prod: all_tests prod_deploy

all_prod: all_tests prod_deploy sfa_deploy

db_bkup:
	cd $(DATA_DIR); ./bkup.sh

db_local_restore:
	cd $(DATA_DIR); ./restore.sh

new_core:
	pip uninstall backendcore
	pip install git+ssh://git@github.com/AthenaKouKou/BackEndCore.git

local_core:
	pip uninstall backendcore
	pip install git+file://$(MIX_HOME)/BackEndCore/

jupdate:
	cd $(JOURNAL_DIR); git pull origin main

create_heroku: FORCE
	heroku login
	heroku git:remote -a $(HEROKU_APP)
	# set up heroku env vars:
	heroku config:set KOUKOU_HOME="/app"

pull: new_core
	git pull
	git submodule update
