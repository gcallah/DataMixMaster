# Copyright 2020 API MixMaster LLC. All rights reserved.
PKG = datasource
include ../common.mk
# since we don't want to run our tests against the test db, set:
export TEST_MODE = 0

tests: lint pytests
	cd data_repos; make tests
