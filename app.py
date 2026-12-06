from pathlib import Path

import streamlit as st

from lineage import build_graph, dataframe_to_excel, dataframe_to_pdf, lineage_frame, walk_directory_for_sas_files

# --- Streamlit App Interface ---
st.set_page_config(page_title="SAS Lineage Extractor", layout="wide")
st.title("📊 SAS Deep Lineage Extractor")

mode = st.radio("Choose input mode", ["Upload Files", "Directory Scan"])

sas_files = []

if mode == "Upload Files":
    uploaded_files = st.file_uploader("Upload SAS files", type="sas", accept_multiple_files=True)
    if uploaded_files:
        for file in uploaded_files:
            sas_files.append((file.name, file.read().decode("utf-8", errors="ignore")))
else:
    folder = st.text_input("Enter path to directory containing .sas files", "")
    if folder and Path(folder).exists():
        discovered_files = walk_directory_for_sas_files(folder)
        for file_path in discovered_files:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                sas_files.append((str(file_path.name), f.read()))

enable_graph = st.checkbox("Show dependency graph", value=True)

if sas_files:
    df = lineage_frame(sas_files)

    if not df.empty:
        st.subheader("🔍 Extracted Lineage")
        st.dataframe(df)

        st.download_button("📥 Download Excel", dataframe_to_excel(df), file_name="lineage_output.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.download_button("📄 Download PDF", data=dataframe_to_pdf(df), file_name="lineage_report.pdf", mime="application/pdf")

        if enable_graph:
            st.subheader("📈 Lineage Dependency Graph")
            st.graphviz_chart(build_graph(df))
    else:
        st.warning("No lineage data found.")
