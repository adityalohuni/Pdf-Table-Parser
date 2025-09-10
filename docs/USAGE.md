# Usage Guide for PDF Table Parser

## Overview
This CLI tool allows you to **extract tables from PDFs**, **filter** specific rows and columns, **merge** or **split** tables, and **export** them in various formats.

## Basic Commands

### 1. Extract Tables from a PDF
Extract all tables and save them as a CSV file:
```sh
pdf-table-parser input.pdf --export csv --output output.csv
```

Extract as JSON:
```sh
pdf-table-parser input.pdf --export json --output output.json
```

### 2. Filtering Columns
Extract only specific columns by name:
```sh
pdf-table-parser input.pdf --filter-cols "Name" "Age"
```

### 3. Filtering Rows
Extract rows matching a condition (e.g., Age > 30):
```sh
pdf-table-parser input.pdf --filter-rows "Age > 30"
```

### 4. Merging Tables
Merge tables from multiple PDFs into a single output:
```sh
pdf-table-parser file1.pdf file2.pdf --merge --export csv --output merged.csv
```

### 5. Splitting Tables
Split tables into two separate files based on a condition:
```sh
pdf-table-parser input.pdf --split "Status == 'Active'"
```
This creates `active.csv` and `inactive.csv`.

### 6. Choosing Extraction Method
Use `pdfplumber` (default) or `camelot`:
```sh
pdf-table-parser input.pdf --method camelot
```

### 7. Specifying a Page Range
Extract tables from specific pages:
```sh
pdf-table-parser input.pdf --pages 1-3
```

## Advanced Usage

### Extracting Multiple Tables Separately
If a PDF has multiple tables:
```sh
pdf-table-parser input.pdf --export csv --output table1.csv
pdf-table-parser input.pdf --export csv --output table2.csv
```

### Exporting to Excel
Save tables as an Excel file:
```sh
pdf-table-parser input.pdf --export xlsx --output output.xlsx
```

## Help and Documentation
To see all available options:
```sh
pdf-table-parser --help
```

## Troubleshooting
- **Table detection issues?** Try using `--method camelot`.
- **Incorrect data extraction?** Some PDFs require OCR; use external tools before parsing.
- **Encoding issues?** Ensure your terminal supports UTF-8.

## Examples
Extracting all tables from a financial report:
```sh
pdf-table-parser report.pdf --export csv --output financial_data.csv
```

Filtering customer data:
```sh
pdf-table-parser customers.pdf --filter-cols "Name" "Purchase Amount" --export csv --output filtered.csv
```

Merging multiple invoices into one file:
```sh
pdf-table-parser invoice1.pdf invoice2.pdf --merge --export csv --output all_invoices.csv
```

## Conclusion
This tool simplifies table extraction from PDFs and allows easy filtering, merging, and exporting. 🚀

