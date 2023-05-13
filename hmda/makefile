# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = hmda
include ../common.mk
export TEST_DB = 1

FLDS_DESCRS = flds_descrs.py

display: FORCE
	git pull origin master
	nano $(FLDS_DESCRS)
	flake8 $(FLDS_DESCRS)
	git commit $(FLDS_DESCRS) -m "Adding better column headers"
	git push origin master
