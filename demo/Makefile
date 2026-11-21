ACTIVATE := source ../.venv/bin/activate
PYTHONPATH := .

all:
	$(ACTIVATE) && which python && python --version
	$(ACTIVATE) && black . && isort . && ty check && pyright
	$(ACTIVATE) && ./pandas_with_backend_present.py