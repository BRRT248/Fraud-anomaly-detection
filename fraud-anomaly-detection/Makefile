PY?=python

simulate:
	$(PY) -m src.data.simulate --n 20000 --out data/tx.csv

detect:
	$(PY) -m src.models.detect --data data/tx.csv --artifacts artifacts

figures:
	$(PY) -m src.analysis.plots --artifacts artifacts --outdir figures
