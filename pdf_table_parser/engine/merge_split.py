import pandas as pd
from pdf_table_parser.engine import utils

def merge_tables(tables: list, axis: int = 0) -> pd.DataFrame:
    """
    Merges multiple tables along rows (axis=0) or columns (axis=1).
    Assumes each table is a pandas DataFrame.
    """
    try:
        merged_table = pd.concat(tables, axis=axis, ignore_index=True)
        utils.log_operation(f"Merged {len(tables)} tables along axis {axis}.")
        return merged_table
    except Exception as e:
        utils.log_operation(f"Error merging tables: {e}", level="ERROR")
        return tables[0] if tables else pd.DataFrame()


def split_table(table: pd.DataFrame, split_condition: str) -> tuple:
    """
    Splits a table into two parts based on a condition.
    Returns a tuple of two DataFrames: (matching_rows, non_matching_rows).
    The condition should be a valid pandas query string.
    """
    try:
        matching = table.query(split_condition)
        non_matching = table.drop(matching.index)
        utils.log_operation(f"Split table using condition '{split_condition}'. Matching rows: {len(matching)}, Non-matching: {len(non_matching)}")
        return matching, non_matching
    except Exception as e:
        utils.log_operation(f"Error splitting table with condition '{split_condition}': {e}", level="ERROR")
        return table, pd.DataFrame()
