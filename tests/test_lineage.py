from pathlib import Path

from lineage import build_graph, dataframe_to_excel, dataframe_to_pdf, lineage_frame, parse_sas_file

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "etl.sas"


def test_infile_set_and_merge():
    rows = parse_sas_file(EXAMPLE.read_text(), "etl.sas")
    pairs = {(r["target"], r["source"] or r["source_file"]) for r in rows}
    assert pairs == {
        ("raw_orders", "/data/orders.csv"),
        ("orders_clean", "raw_orders"),
        ("customer_orders", "orders_clean"),
        ("customer_orders", "crm.customers"),
    }


def test_dataset_options_and_by_on_same_line_are_ignored():
    rows = parse_sas_file("data out;\nset a(keep=x y) b; by id;\nrun;", "f.sas")
    assert [r["source"] for r in rows] == ["a", "b"]


def test_no_lineage_gives_empty_frame():
    df = lineage_frame([("empty.sas", "proc print data=x; run;")])
    assert df.empty
    assert list(df.columns) == ["target", "source", "source_file", "sas_file"]


def test_exports():
    df = lineage_frame([("etl.sas", EXAMPLE.read_text())])
    assert dataframe_to_excel(df)[:2] == b"PK"
    assert dataframe_to_pdf(df)[:4] == b"%PDF"
    assert "crm.customers" in build_graph(df).source
