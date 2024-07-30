# Make sure you have KOUKOU_HOME set before running this.
include common.mk

user_report: FORCE
	cd $(REPORTS_DIR); make user_report

dev_env:
	pip3 install --upgrade pip
	pip3 install -r requirements-dev.txt
	sudo apt-get install pandoc
	echo "You need to set these env vars in your startup script"
	cat docs/env_vars_to_set.txt

dev_container: Dockerfile  $(REQ_DIR)/requirements-dev.txt
	docker build -t apimm-dev $(PROJ_DIR)

all_tests: FORCE
	cd $(AQL_DIR); make tests
	cd $(BIBLIOGRAPHY_DIR); make tests
	cd $(CONV_DIR); make tests
	cd $(DATA_DIR); make tests
	cd $(DSRC_DIR); make tests
	cd $(EMAILER_DIR); make tests
	cd $(GLOSS_DIR); make tests
	cd $(HMDA_DIR); make tests
	cd $(LIB_DIR); make tests
	cd $(REPORT_DIR); make tests
	cd $(SECURITY_DIR); make tests
	cd $(SERVER_DIR); make tests
	cd $(SFA_DIR); make tests
	cd $(TEMPLATE_DIR); make tests
	cd $(USER_DATA_DIR); make tests

tests: FORCE
	echo "Run make all_tests from top level dir."

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pydoc3 -f --html -o $(DOCS_DIR) -c show_source_code=False --skip-errors $(AQL_DIR) $(SERVER_DIR) $(LIB_DIR) $(SCRIPTS_DIR)

github:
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

submodules_setup:
	git submodule init
	git submodule update

journal_update:
	cd $(JOURNAL_DIR); git pull origin main

create_heroku: FORCE
	heroku login
	heroku git:remote -a $(HEROKU_APP)
	# set up heroku env vars:
	heroku config:set KOUKOU_HOME="/app"
