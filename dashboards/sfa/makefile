# Copyright 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

DASH_OUT_DIR = $(DASH_DIR)/$(WHICH_DASH)
REACT_BUILD_DIR = $(DASH_OUT_DIR)/static/react
SFA_DIR = $(DASH_DIR)/sfa
TEMPLATE_DIR = $(SFA_DIR)/templates
INCS = $(TEMPLATE_DIR)/*.txt

all_local: rename_graph_artifacts menu clean

# React build artifacts don't have consistant names.
# So that we have predictable names to source
# the style sheets and javascript in dashboard pages' html,
# rename them here.
# It is the author's belief that each of the following file renames
# should rename one and only one file. The wildcard * searching is
# to get around not knowing the react artifacts' names a priori.
rename_graph_artifacts:
	mv $(REACT_BUILD_DIR)/static/css/main.*.chunk.css $(REACT_BUILD_DIR)/static/css/main.graph_build.chunk.css
	mv $(REACT_BUILD_DIR)/static/js/main.*.chunk.js $(REACT_BUILD_DIR)/static/js/main.graph_build.chunk.js
	mv $(REACT_BUILD_DIR)/static/js/2.*.chunk.js $(REACT_BUILD_DIR)/static/js/2.graph_build.chunk.js
	mv $(REACT_BUILD_DIR)/static/js/3.*.chunk.js $(REACT_BUILD_DIR)/static/js/3.graph_build.chunk.js
	mv $(REACT_BUILD_DIR)/static/js/runtime-main.*.js $(REACT_BUILD_DIR)/static/js/runtime-main.graph_build.js

menu:
	cd ..; sh create_menu.sh $(TEMPLATE_DIR)/struct.txt > $(TEMPLATE_DIR)/sidebar.txt

clean:
	touch $(PTML_DIR)/*.ptml; make local
