PKG = sfa
export TEST_DB = 1

export HEADER = "************************************************************"
export MSG = "Running tests for:"
export FOOTER = $(HEADER)

tests:
	@echo "\n$(HEADER)\n$(MSG) fontinilla\n$(FOOTER)\n"
	cd fontinilla; make tests
	@echo "\n$(HEADER)\n$(MSG) risk_span\n$(FOOTER)\n"
	cd risk_span; make tests
	@echo "\n$(HEADER)\n$(MSG) securities\n$(FOOTER)\n"
	cd securities; make tests
