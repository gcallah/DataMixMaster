# Copyright © 2020 API MixMaster LLC. All rights reserved.
PKG = sfa.risk_span
include ../../common.mk
export TEST_DB = 1

tests: lint pytests
	cd common; make lint
	cd gross_issuance; make lint
	cd servicer_perf; make lint

