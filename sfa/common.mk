UTILS_DIR = $(KOUKOU_HOME)/utils
SFA_DIR = $(KOUKOU_HOME)/sfa

export TEMPLATE_DIR = $(SFA_DIR)/templates

INCS = $(TEMPLATE_DIR)/*.txt

FORCE:

local: $(HTMLFILES) $(INCS)

%.html: $(PTML_DIR)/%.ptml $(INCS)
	python3 $(UTILS_DIR)/html_checker.py $< 
	$(UTILS_DIR)/html_include.awk <$< >$@

clean:
	touch $(PTML_DIR)/*.ptml; make local
