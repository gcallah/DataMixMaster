# Need to export as ENV var
export SOURCE_DIR = ./source
export DOCS_DIR = ./docs
export SPHINX_DIR = $(DOCS_DIR)/sphinx_source
export TEST_DATA = test_data
export CODE_DIR = ./source
export HTML_DIR = ./source/template
export DOCKER_DIR = ./docker
export REQUIREMENTS_DIR = ./requirements
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find source -name \*.py)

FORCE:

dev_container: Dockerfile  $(REQUIREMENTS_DIR)/dev.txt
	docker build -t apimm-dev .

tests: $(PYTHONFILES)
	cd $(SOURCE_DIR); make tests

docs: $(PYTHONFILES) $(DOCS_DIR)/makefile $(SPHINX_DIR)/conf.py $(SPHINX_DIR)/index.rst
	cd $(DOCS_DIR); make html

prod: $(INCS) tests docs
	-git commit -a 
	git pull origin master
	git push origin master
