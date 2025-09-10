import pytest
import pandas as pd
import os
from pdf_table_parser.engine import export

def test_export_to_csv():
    df = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [30, 40]})
    export.export_to_csv(df, "tests/output.csv")
    
    assert os.path.exists("tests/output.csv")

def test_export_to_json():
    df = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [30, 40]})
    export.export_to_json(df, "tests/output.json")
    
    assert os.path.exists("tests/output.json")
