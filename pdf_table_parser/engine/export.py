import pandas as pd
from pdf_table_parser.engine import utils

def export_to_csv(table: pd.DataFrame, output_path: str):
    """
    Exports the table to a CSV file.
    """
    try:
        table.to_csv(output_path, index=False)
        utils.log_operation(f"Exported table to CSV at {output_path}")
    except Exception as e:
        utils.log_operation(f"Error exporting table to CSV: {e}", level="ERROR")


def export_to_json(table: pd.DataFrame, output_path: str):
    """
    Exports the table to a JSON file.
    """
    try:
        table.to_json(output_path, orient="records", lines=True)
        utils.log_operation(f"Exported table to JSON at {output_path}")
    except Exception as e:
        utils.log_operation(f"Error exporting table to JSON: {e}", level="ERROR")
