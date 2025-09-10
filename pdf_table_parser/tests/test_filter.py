import pytest
import pandas as pd
from pdf_table_parser.engine import filter

def test_filter_columns():
    df = pd.DataFrame({"A": [1, 2], "B": [3, 4], "C": [5, 6]})
    filtered_df = filter.filter_columns(df, ["A", "B"])
    
    assert list(filtered_df.columns) == ["A", "B"]

def test_filter_rows():
    df = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [30, 40]})
    filtered_df = filter.filter_rows(df, "Age > 30")
    
    assert len(filtered_df) == 1
    assert filtered_df.iloc[0]["Name"] == "Bob"
