ACTIVATE := source ../.venv/bin/activate
export PYTHONPATH := $(PYTHONPATH):.

all:
	$(ACTIVATE) && ./pandas_with_backend_present.py
	$(ACTIVATE) && black . && isort . && ty check && pyright
