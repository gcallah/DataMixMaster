# Copyright © 2020 API MixMaster LLC. All rights reserved.

export DATA_DIR = ../data
export HTML_TEMPLATES = ../frontend/templates
export SCRIPTS_DIR = .

FORCE:

tests: FORCE
	pytest --verbose --cov-config=.coveragerc --cov=scripts
