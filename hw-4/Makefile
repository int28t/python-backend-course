.DEFAULT_GOAL := run

PYTHON := venv/bin/python3

.PHONY: venv install_requirements run test clear

venv: $(PYTHON)

$(PYTHON):
	python3 -m venv venv

install_requirements: venv
	$(PYTHON) -m pip install -r requirements.txt

run: install_requirements
	$(PYTHON) server.py

test: install_requirements
	$(PYTHON) -m pytest -v test_controllers.py

clear:
	rm -rf venv
