# Copyright 2020 API MixMaster LLC. All rights reserved.
include ../common.mk

DASH_OUT_DIR = $(DASH_DIR)/$(WHICH_DASH)
REACT_BUILD_DIR = $(DASH_OUT_DIR)/static/react
GRAPH_ARTIFACT_DIR = $(REACT_BUILD_DIR)
GRAPH_CSS_DIR = $(GRAPH_ARTIFACT_DIR)/static/css
GRAPH_JS_DIR = $(GRAPH_ARTIFACT_DIR)/static/js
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
	mv $(GRAPH_CSS_DIR)/main.*.chunk.css $(GRAPH_CSS_DIR)/main.graph_build.chunk.css
	mv $(GRAPH_JS_DIR)/main.*.chunk.js $(GRAPH_JS_DIR)/main.graph_build.chunk.js
	mv $(GRAPH_JS_DIR)/2.*.chunk.js $(GRAPH_JS_DIR)/2.graph_build.chunk.js
	mv $(GRAPH_JS_DIR)/3.*.chunk.js $(GRAPH_JS_DIR)/3.graph_build.chunk.js
	mv $(GRAPH_JS_DIR)/runtime-main.*.js $(GRAPH_JS_DIR)/runtime-main.graph_build.js

menu:
	cd ..; sh create_menu.sh $(TEMPLATE_DIR)/struct.txt > $(TEMPLATE_DIR)/sidebar.txt

clean:
	touch $(PTML_DIR)/*.ptml; make local
