.PHONY: check validate test
PYTHON ?= python3

check: validate test

validate:
	$(PYTHON) scripts/validate_template.py

test:
	$(PYTHON) -m unittest discover -s tests -v
