.PHONY: data charts test sensitivity clean all help

PYTHON := python3
SRC := src

help:
	@echo "Available targets:"
	@echo "  make data        - extract sources, build deflators, save pickles"
	@echo "  make charts      - build all 4 publication charts"
	@echo "  make test        - run regression locks on verified values"
	@echo "  make sensitivity - run alpha sweep {0, 0.3, 0.5, 0.7, 1.0}"
	@echo "  make clean       - remove generated artifacts (pickles, charts)"
	@echo "  make all         - data + charts"

all: data charts

# Edit these to match your actual src/ filenames after porting from Phase 0 archive.
data:
	$(PYTHON) $(SRC)/build_data_pkl.py

charts:
	$(PYTHON) $(SRC)/v6_charts12.py
	$(PYTHON) $(SRC)/v6_chart3.py
	$(PYTHON) $(SRC)/v6_chart4.py

test:
	pytest tests/ -v

sensitivity:
	$(PYTHON) $(SRC)/sensitivity.py

clean:
	rm -rf data/derived/*.pkl
	rm -rf output/charts/*.png
