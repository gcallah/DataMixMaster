# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first three.
SPHINXOPTS    ?=
SPHINXAPIDOC  ?= sphinx-apidoc
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = sphinx_source
BUILDDIR      = .


# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help makefile

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: makefile
	@$(SPHINXAPIDOC) -f -o "$(SOURCEDIR)" ../source/ ../source/tests/*
	cp ../README.rst ./$(SOURCEDIR)/README.rst
	@$(SPHINXBUILD) -M $(@) "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
