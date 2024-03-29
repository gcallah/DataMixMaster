PKG = datasource
include ../common.mk

tests: lint pytests
	cd bulk_adders; make lint
	cd sources; make lint
