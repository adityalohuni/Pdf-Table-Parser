import pytest
import pandas as pd
from pdf_table_parser.engine import merge_split

def test_merge_tables():
    df1 = pd.DataFrame({"A": [1, 2]})
    df2 = pd.DataFrame({"A": [3, 4]})
    
    merged_df = merge_split.merge_tables([df1, df2])
    assert len(merged_df) == 4

def test_split_table():
    df = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [30, 40]})
    table1, table2 = merge_split.split_table(df, "Age > 30")
    
    assert len(table1) == 1
    assert table1.iloc[0]["Name"] == "Bob"
