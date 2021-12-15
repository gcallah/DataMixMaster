# Copyright 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

REACT_DEMO_DIR = $(DASH_DIR)/react_demo
TEMPLATE_DIR = $(REACT_DEMO_DIR)/templates
INCS = $(TEMPLATE_DIR)/*.txt
export TEMPLATE_DIR = $(REACT_DEMO_DIR)/templates

all_local: menu clean

menu:
	cd ..; sh create_menu.sh $(TEMPLATE_DIR)/struct.txt > $(TEMPLATE_DIR)/sidebar.txt

clean:
	touch $(PTML_DIR)/*.ptml; make local
