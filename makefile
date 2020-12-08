# Copyright © 2020 API MixMaster LLC. All rights reserved.
# Need to export as ENV var
export SOURCE_DIR = ./source
export LIB_DIR = ./common
export DOCS_DIR = ./docs
export HTML_DOCS_DIR = $(DOCS_DIR)/source
export TEST_DATA = test_data
export CODE_DIR = ./source
export HTML_DIR = ./source/template
export DOCKER_DIR = ./docker
export REQUIREMENTS_DIR = ./requirements
export SCRIPTS_DIR = ./scripts
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find source -name \*.py)

FORCE:

dev_env: FORCE
	pip3 install -r requirements/dev.txt

dev_container: Dockerfile  $(REQUIREMENTS_DIR)/dev.txt
	docker build -t apimm-dev .

tests: $(PYTHONFILES)
	cd $(SOURCE_DIR); make tests
	cd $(LIB_DIR); make tests
	cd $(SCRIPTS_DIR); make tests

docs: $(PYTHONFILES)
	rm -rf $(HTML_DOCS_DIR)
	pdoc3 --force --html --output-dir $(DOCS_DIR) --config show_source_code=False $(SOURCE_DIR)

prod: $(INCS) tests docs
	-git commit -a
	git pull origin master
	git push origin master
