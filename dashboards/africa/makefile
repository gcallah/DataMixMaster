# Copyright 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

AFRICA_DIR = $(DASH_DIR)/africa
TEMPLATE_DIR = $(AFRICA_DIR)/templates
INCS = $(TEMPLATE_DIR)/*.txt
export TEMPLATE_DIR = $(AFRICA_DIR)/templates

all_local: menu clean

menu:
	cd ..; sh create_menu.sh $(TEMPLATE_DIR)/struct.txt > $(TEMPLATE_DIR)/sidebar.txt

clean:
	touch $(PTML_DIR)/*.ptml; make local
