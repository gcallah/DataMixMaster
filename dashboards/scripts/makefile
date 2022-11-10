# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = dashboards.scripts
include ../../common.mk

SFA_DIR = 'sfa'

export HTML_TEMPLATES = $(PROJ_DIR)/$(SFA_DIR)/templates

# Not much testing here yet:
tests:
	cd $(SFA_DIR); make lint

sfa_data:
	cd $(SFA_DIR); make sfa_data

africa_data:
	cd africa; make africa_data
