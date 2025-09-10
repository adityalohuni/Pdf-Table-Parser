import pytest
import pandas as pd
from pdf_table_parser.engine import parser

def test_extract_tables():
    """Test if tables can be extracted from a sample PDF."""
    tables = parser.extract_tables("tests/sample.pdf", method="pdfplumber")
    assert isinstance(tables, list)
    assert len(tables) > 0
    assert isinstance(tables[0], pd.DataFrame)

def test_clean_table_data():
    """Test if table cleaning works correctly."""
    data = {"Name": [" Alice ", "Bob"], "Age": [" 30 ", "40 "]}
    df = pd.DataFrame(data)
    cleaned_df = parser.clean_table_data(df)
    
    assert cleaned_df["Name"].iloc[0] == "Alice"
    assert cleaned_df["Age"].iloc[1] == "40"
