# Copyright 2020 API MixMaster LLC. All rights reserved.
PKG = api_server
include ../common.mk
export TEST_DB = 1

tests: lint pytests
	cd apis; make lint
