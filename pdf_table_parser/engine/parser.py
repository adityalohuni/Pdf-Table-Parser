import pdfplumber
import camelot
import pandas as pd
from pdf_table_parser.engine import utils

def extract_tables(pdf_path: str, method: str = "pdfplumber") -> list:
    """
    Extracts tables from a PDF file using the chosen method.
    Returns a list of pandas DataFrames.
    """
    tables = []
    try:
        if method == "pdfplumber":
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    raw_table = page.extract_table()
                    if raw_table:
                        df = pd.DataFrame(raw_table[1:], columns=raw_table[0])
                        df = clean_table_data(df)
                        tables.append(df)
        elif method == "camelot":
            # Camelot returns a TableList; each table has a df attribute.
            cam_tables = camelot.read_pdf(pdf_path, pages="all")
            for t in cam_tables:
                df = t.df
                # Optionally set first row as header
                df.columns = df.iloc[0]
                df = df[1:]
                df = clean_table_data(df)
                tables.append(df)
        utils.log_operation(f"Extracted {len(tables)} tables from {pdf_path}")
    except Exception as e:
        utils.log_operation(f"Error extracting tables: {e}", level="ERROR")
    return tables


def clean_table_data(table: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans extracted table data.
    Removes empty rows and strips whitespace from headers and data.
    """
    # Remove rows that are completely empty
    table = table.dropna(how="all")
    # Strip whitespace from column names
    table.columns = [col.strip() if isinstance(col, str) else col for col in table.columns]
    # Strip whitespace from string values in cells
    for col in table.columns:
        table[col] = table[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
    return table
