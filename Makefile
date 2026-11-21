ACTIVATE := source .venv/bin/activate
export PYTHONPATH := $(PYTHONPATH):.

all:
	head -20 ReadMe.md

.venv:
	which uv || curl -LsSf https://astral.sh/uv/install.sh | sh
	uv venv

install: .venv
	$(ACTIVATE) && uv sync
	$(ACTIVATE) && pre-commit install
