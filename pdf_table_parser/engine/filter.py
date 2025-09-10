import pandas as pd
from pdf_table_parser.engine import utils

def filter_columns(table: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Filters specific columns from the table.
    Only columns that exist in the table are returned.
    """
    valid_cols = [col for col in columns if col in table.columns]
    if not valid_cols:
        utils.log_operation("None of the specified columns were found in the table.", level="WARNING")
        return table
    filtered_table = table[valid_cols]
    utils.log_operation(f"Filtered table to columns: {valid_cols}")
    return filtered_table


def filter_rows(table: pd.DataFrame, condition: str) -> pd.DataFrame:
    """
    Filters rows based on a condition using pandas.query.
    Condition should be a valid pandas query string (e.g., 'Age > 30').
    """
    try:
        filtered_table = table.query(condition)
        utils.log_operation(f"Filtered rows using condition: {condition}. Rows before: {len(table)}, after: {len(filtered_table)}")
        return filtered_table
    except Exception as e:
        utils.log_operation(f"Error filtering rows with condition '{condition}': {e}", level="ERROR")
        return table
