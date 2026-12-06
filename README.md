# SAS Deep Lineage Extractor

[![tests](https://github.com/rahul21chavan/sas-lineage-extractor/actions/workflows/tests.yml/badge.svg)](https://github.com/rahul21chavan/sas-lineage-extractor/actions/workflows/tests.yml)

![Lineage table and dependency graph for examples/etl.sas](docs/screenshot.png)

<sub>Lineage table and dependency graph for examples/etl.sas.</sub>

A Streamlit app that parses SAS programs and maps data lineage: which datasets and input files feed each output dataset.

## Features

- Upload one or more `.sas` files
- Parses `DATA`, `SET`, `MERGE` and `INFILE` statements to build source-to-target lineage
- Shows the lineage as a Graphviz diagram
- Exports the lineage table to Excel and a PDF report

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Try it with [`examples/etl.sas`](examples/etl.sas). The Graphviz system package is also needed to render diagrams.

## Tests

```bash
pip install pytest
pytest -q
```

## Layout

- `lineage.py`: parsing and Excel/PDF/graph export (no Streamlit, easy to test and reuse)
- `app.py`: Streamlit UI
- `tests/`: unit tests

## Tech stack

Python · Streamlit · Pandas · Graphviz · fpdf2

## License

[MIT](LICENSE)
