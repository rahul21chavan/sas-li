"""SAS lineage parsing and export helpers, kept free of Streamlit so they can be tested."""
import re
from io import BytesIO
from pathlib import Path

import pandas as pd

COLUMNS = ["target", "source", "source_file", "sas_file"]


def _dataset_names(fragment):
    """Dataset names from the text after SET/MERGE, e.g. 'lib.a(keep=x) b; by id;' -> ['lib.a', 'b']."""
    fragment = fragment.split(";", 1)[0]
    fragment = re.sub(r"\([^)]*\)", " ", fragment)  # drop dataset options like (keep=...)
    return re.findall(r"[\w.&]+", fragment)


def parse_sas_file(file_content, filename):
    """Return one lineage row per source dataset or input file feeding a DATA step."""
    lineage = []
    current_target = None

    for line in file_content.splitlines():
        line = line.strip().lower()
        if line.startswith("data "):
            match = re.match(r"data\s+([\w.]+)", line)
            if match:
                current_target = match.group(1)
        elif line.startswith("set ") or line.startswith("merge "):
            for src in _dataset_names(line.split(" ", 1)[1]):
                lineage.append({"target": current_target, "source": src, "source_file": "", "sas_file": filename})
        elif "infile" in line:
            match = re.search(r"infile\s+['\"]([^'\"]+)['\"]", line)
            if match:
                lineage.append({"target": current_target, "source": "", "source_file": match.group(1), "sas_file": filename})

    return lineage


def lineage_frame(files):
    """Build a DataFrame from an iterable of (filename, content) pairs."""
    rows = []
    for name, content in files:
        rows.extend(parse_sas_file(content, name))
    return pd.DataFrame(rows, columns=COLUMNS)


def walk_directory_for_sas_files(folder):
    return sorted(Path(folder).rglob("*.sas"))


def dataframe_to_excel(df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Lineage")
    return output.getvalue()


def dataframe_to_pdf(df):
    from fpdf import FPDF

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "SAS Lineage Report", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", size=10)

    widths = [40, 40, 60, 40]
    for width, header in zip(widths, ["Target", "Source", "Source File", "SAS File"]):
        pdf.cell(width, 10, header, border=1)
    pdf.ln()
    for _, row in df.iterrows():
        for width, col in zip(widths, COLUMNS):
            pdf.cell(width, 10, str(row[col] or ""), border=1)
        pdf.ln()
    return bytes(pdf.output())


def build_graph(df):
    """Graphviz digraph with an edge from each source to its target."""
    import graphviz

    dot = graphviz.Digraph()
    for _, row in df.iterrows():
        if row["source"]:
            dot.edge(row["source"], row["target"], color="blue")
        if row["source_file"]:
            dot.edge(row["source_file"], row["target"], color="green")
    return dot
