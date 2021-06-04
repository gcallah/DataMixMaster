# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = scripts
include ../common.mk

export PROJ_DIR = ..
export PYTHONPATH = $(PROJ_DIR)
export DATA_DIR = $(PROJ_DIR)/data
export HTML_TEMPLATES = $(PROJ_DIR)/sfa/templates
export SCRIPTS_DIR = .
export SOURCE_DIR = $(PROJ_DIR)/source
export AQL_DIR = $(PROJ_DIR)/queries

sfa_data:
	sh sfa_main.sh
