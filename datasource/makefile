# Copyright 2020 API MixMaster LLC. All rights reserved.
PKG = datasource
include ../common.mk

tests: lint pytests
	cd data_repos; make lint
	cd sources; make lint
