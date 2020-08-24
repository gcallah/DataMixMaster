# Need to export as ENV var
export TEST_DIR = tests
export TEST_DATA = test_data
export CODE_DIR = ./source
export HTML_DIR = ./source/template
export DOCKER_DIR = ./docker
PYLINT = flake8
PYLINTFLAGS =
PYTHONFILES = $(shell find source -name \*.py)
PYTHONFILES += $(shell find tests -name \*.py)

FORCE:

dev_container: $(DOCKER_DIR)/Dockerfile  $(DOCKER_DIR)/requirements-dev.txt
	docker build -t apimm-dev docker

tests: $(PYTHONFILES)
	cd source; make tests

prod: $(INCS) tests
	-git commit -a 
	git pull origin master
	git push origin master
