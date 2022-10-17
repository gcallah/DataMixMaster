# common make vars and targets:
export PROJ_DIR = $(KOUKOU_HOME)
export REQ_DIR = $(PROJ_DIR)
export AQL_DIR = $(PROJ_DIR)/aql
export API_SERVER_DIR = $(PROJ_DIR)/api_server
export PROC_REQ_DIR = $(PROJ_DIR)/api_server
export REPORT_DIR = $(PROJ_DIR)/report
export CONV_DIR = $(REPORT_DIR)/converters
export USER_AUTH_DIR = $(PROJ_DIR)/user_auth
export SFA_DIR = $(PROJ_DIR)/sfa
export REPORTS_DIR = $(PROJ_DIR)/admin
export LIB_DIR = $(PROJ_DIR)/common
export DOCS_DIR = $(PROJ_DIR)/docs
export HTML_DOCS_DIR = $(DOCS_DIR)/source
export TEMPLATE_DIR = $(PROJ_DIR)/templates
export MD_DIR = $(PROJ_DIR)/md
export DATA_DIR = $(PROJ_DIR)/data
export DSRC_DIR = $(PROJ_DIR)/datasource
export API_DATA = $(DATA_DIR)/APIs.json
export CSS_DIR = $(PROJ_DIR)/static/css
export SUBSCRIPTION_DIR = $(PROJ_DIR)/subscription
export DASH_DIR = $(PROJ_DIR)/dashboards
export SCRIPTS_DIR = $(DASH_DIR)/scripts
export AFRICA_DIR = $(DASH_DIR)/africa
export SFA_DIR = $(DASH_DIR)/sfa
export REACT_DEMO_DIR = $(DASH_DIR)/react_demo
export PANDOC = pandoc
export HEROKU_APP = kou-kou-api
export PYLINT = flake8
export PYLINTFLAGS = --exclude=__main__.py
export DASH_OUT_DIR = $(DASH_DIR)/$(WHICH_DASH)
export REACT_BUILD_DIR = $(DASH_OUT_DIR)/static/react

PYTHONFILES = $(shell ls *.py)
PYLINTFLAGS = --max-returns-amount=4 --max-parameters-amount=12 --max-function-length=40
PYTESTFLAGS = -vv --verbose --cov-config=.coveragerc --tb=short -W ignore::FutureWarning

FORCE:

tests: lint pytests

lint: $(patsubst %.py,%.pylint,$(PYTHONFILES))

%.pylint:
	$(PYLINT) $(PYLINTFLAGS) $*.py

pytests: FORCE
	echo $(USER_DB_FILE)
	export TEST_DB=1; pytest $(PYTESTFLAGS) --cov=$(PKG)

# test a python file:
%.py: FORCE
	$(PYLINT) $(PYLINTFLAGS) $@
	pytest -s tests/test_$*.py

nocrud:
	-rm *~
	-rm *.log
	-rm *.out
	-rm .*swp
	-rm *.csv
	-rm $(TESTDIR)/*~
