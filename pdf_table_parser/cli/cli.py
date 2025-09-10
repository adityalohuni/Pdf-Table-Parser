import argparse
import sys
import os
from pdf_table_parser.engine import parser, filter as table_filter, merge_split, export, utils

def parse_arguments():
    """Parses command-line arguments and returns them."""
    parser_arg = argparse.ArgumentParser(
        description="CLI tool to extract tables from PDF, filter, merge/split and export to CSV/JSON."
    )
    parser_arg.add_argument("pdf", help="Path to the PDF file")
    parser_arg.add_argument("--method", default="pdfplumber", choices=["pdfplumber", "camelot"],
                            help="Table extraction method")
    parser_arg.add_argument("--filter-cols", nargs="+", help="List of column names to filter")
    parser_arg.add_argument("--filter-rows", help="Row filter condition (e.g., 'Age > 30')")
    parser_arg.add_argument("--merge", nargs="+", help="Merge multiple tables (provide multiple PDF paths)")
    parser_arg.add_argument("--split", help="Split table condition (e.g., 'Status == \"Active\"')")
    parser_arg.add_argument("--export", choices=["csv", "json"], default="csv", help="Export format")
    parser_arg.add_argument("--output", default="output.csv", help="Output file path")
    return parser_arg.parse_args()


def main():
    args = parse_arguments()

    # Validate the PDF file
    if not os.path.exists(args.pdf) or not utils.validate_pdf(args.pdf):
        utils.log_operation(f"Invalid PDF file: {args.pdf}", level="ERROR")
        sys.exit(1)
    
    # Extract tables from the provided PDF
    tables = parser.extract_tables(args.pdf, method=args.method)
    if not tables:
        utils.log_operation("No tables extracted.", level="ERROR")
        sys.exit(1)
    
    # If multiple tables are extracted, merge them to maintain continuity
    if len(tables) > 1:
        table = merge_split.merge_tables(tables, axis=0)  # Merge tables row-wise
    else:
        table = tables[0]  # Use the only extracted table
   
    # Filter columns if specified
    if args.filter_cols:
        table = table_filter.filter_columns(table, args.filter_cols)
    
    # Filter rows if specified
    if args.filter_rows:
        table = table_filter.filter_rows(table, args.filter_rows)
    
    # Merge tables if multiple PDFs are provided (only as an example)
    if args.merge:
        merged_tables = []
        for pdf_file in args.merge:
            if utils.validate_pdf(pdf_file):
                extracted = parser.extract_tables(pdf_file, method=args.method)
                if extracted:
                    merged_tables.extend(extracted)  # Append all extracted tables

        if merged_tables:
            table = merge_split.merge_tables(merged_tables, axis=0)
    
    # Split table if condition is provided; here we simply log the split result.
    if args.split:
        table1, table2 = merge_split.split_table(table, args.split)
        utils.log_operation(f"Table split into {len(table1)} and {len(table2)} rows respectively.")
        # For simplicity, we overwrite table with the first part. In a real tool, you might output both.
        table = table1

    # Export table to the desired format
    if args.export == "csv":
        export.export_to_csv(table, args.output)
    elif args.export == "json":
        export.export_to_json(table, args.output)
    
    utils.log_operation("Operation completed successfully.", level="INFO")


if __name__ == "__main__":
    main()
