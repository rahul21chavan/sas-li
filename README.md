# SAS Deep Lineage Extractor

A Streamlit app that parses SAS programs and maps data lineage: which datasets and input files feed each output dataset.

## Features

- Upload one or more `.sas` files
- Parses `DATA`, `SET`, `MERGE` and `INFILE` statements to build source-to-target lineage
- Shows the lineage as a Graphviz diagram
- Exports the lineage table to Excel and a PDF report

## Run locally

```bash
pip install streamlit pandas graphviz fpdf openpyxl
streamlit run sas_lineage_app_final.py
```

The Graphviz system package is also needed to render diagrams. `sas_lineage_app.py` is an earlier version.

## Tech stack

Python · Streamlit · Pandas · Graphviz · FPDF

## License

[MIT](LICENSE)
