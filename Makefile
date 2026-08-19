PYTHON = python3
VENV = .venv

REQUIREMENTS = requirements.txt

VENV_BIN = $(VENV)/bin

PYTHON_PATH = $(VENV_BIN)/python
PIP_PATH = $(VENV_BIN)/pip

RM = rm
RM_FLAGS = -rf

CACHE = ./__pycache__ .mypy_cache .flake8

FILES = ./algo.py \
		./hub.py \
		./main.py \
		./metaclass.py \
		./parsers.py \
		./simulation.py \
		./enum_type.py \
		./line.py \
		./metadata.py \
		./path.py \
		./graph.py \
		./logger.py \
		./parser.py \
		./read_file.py

MAIN = main.py

MYPY = mypy
MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs


run: env
	$(PYTHON_PATH) $(MAIN) $(ARGS)


env:
	@if [ ! -d "$(VENV)" ]; then $(PYTHON) -m venv $(VENV); fi


install: env
	@$(PIP_PATH) install -r $(REQUIREMENTS)


lint: env
	@$(PYTHON_PATH) -m $(MYPY) $(FILES) $(MYPY_FLAGS)
	@$(PYTHON_PATH) -m flake8 $(FILES)


clean:
	$(RM) $(RM_FLAGS) $(CACHE)
	$(RM) $(RM_FLAGS) $(VENV)


debug:
	$(PYTHON_PATH) -m pdb $(MAIN) $(ARGS)


lint:
	@$(PYTHON_PATH) -m flake8 $(FILES)
	@$(PYTHON_PATH) -m $(MYPY) $(FILES) --strict
