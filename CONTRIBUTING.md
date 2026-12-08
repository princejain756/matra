# Contributing

Use Python 3.12 or newer. Create an isolated environment, install with `python -m pip install -e '.[dev]'`, and run `PYTHONPATH=src python -m pytest -q`. The `verify/pdfjs-harness` also requires Node.js and its local dependencies.

Keep expected Unicode annotations independent of implementation output. Do not add personally identifiable information or raw customer PDFs to public git. Raw wild inputs belong in ignored `corpus/wild_raw/`; document any exclusions from corpus metrics. Follow `AGENTS.md` and the package and test contracts.
