# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = data
include ../common.mk

fred_api:
	@echo "*** WARNING *** THIS SCRIPT DOES NOT YET CONNECT TO OUR PRODUCTION DB ***"
	@read -p "Enter new data source name: " API_NAME; read -p "Enter stype: " STYPE; read -p "Enter series id: " SERIES_ID; read -p "Enter category: " CAT; \
	python3 $(DATA_DIR)/fred.py "$$API_NAME" "$$STYPE" "$$SERIES_ID" "$$CAT"
