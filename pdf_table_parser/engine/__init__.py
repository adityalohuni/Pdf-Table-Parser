"""
pdf_table_parser - A CLI tool for extracting, filtering, merging, and exporting tables from PDFs.

Modules:
- parser: Extracts tables from PDFs using pdfplumber or camelot.
- filter: Filters columns and rows from extracted tables.
- merge_split: Merges multiple tables or splits them based on conditions.
- export: Exports tables to CSV or JSON.
- utils: Utility functions for logging and validation.

Usage:
    from pdf_table_parser import parser, filter, merge_split, export, utils
"""

__version__ = "1.0.0"
__author__ = "GPT4oMini"
__license__ = "MIT"

# Import core functionalities
from .parser import extract_tables, clean_table_data
from .filter import filter_columns, filter_rows
from .merge_split import merge_tables, split_table
from .export import export_to_csv, export_to_json
from .utils import validate_pdf, log_operation
