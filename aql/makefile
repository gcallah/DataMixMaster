# Copyright © 2021 API MixMaster LLC. All rights reserved.

export DATA_DIR = ../data
export HTML_TEMPLATES = ../frontend/templates
export API_DATA = ../data/APIs.json
export AQL_DIR = ../queries
export SOURCE_DIR = ../source
export CSS_DIR = ../static/css

FORCE:

tests: FORCE
	pytest --verbose --cov-config=.coveragerc --cov=scripts
