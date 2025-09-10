# PDF Table Parser

A **CLI tool** to extract tables from PDF files, filter columns and rows, merge/split tables, and export data in CSV/JSON formats.

## Features
- **Extract** tables from PDFs using `pdfplumber` or `camelot`
- **Filter** specific columns and rows based on conditions
- **Merge** tables from multiple PDFs
- **Split** tables based on conditions
- **Export** tables to **CSV** and **JSON** formats
- **Easy to use CLI** with multiple options for customization

## Installation

### Using `pip`
```sh
pip install -r requirements.txt
```

### Using `Poetry`
```sh
poetry install
```

### Using `setuptools`
```sh
python setup.py install
```

## Usage

### Extracting tables from a PDF
```sh
pdf-table-parser sample.pdf --export csv --output output.csv
```
This extracts tables and saves them to `output.csv`.

### Filtering Columns
Extract only specific columns:
```sh
pdf-table-parser sample.pdf --filter-cols "Name" "Age"
```

### Filtering Rows
Filter rows based on conditions:
```sh
pdf-table-parser sample.pdf --filter-rows "Age > 30"
```

### Merging Tables from Multiple PDFs
```sh
pdf-table-parser sample1.pdf sample2.pdf --merge --export csv --output merged.csv
```

### Splitting a Table
```sh
pdf-table-parser sample.pdf --split "Status == 'Active'"
```
This splits the table into two files: one where `Status == 'Active'` and another with the rest.

### Using `camelot` Instead of `pdfplumber`
```sh
pdf-table-parser sample.pdf --method camelot
```

## Advanced Usage

### Extracting Multiple Tables
If a PDF has multiple tables, extract and process them separately:
```sh
pdf-table-parser sample.pdf --export csv --output table1.csv
pdf-table-parser sample.pdf --export csv --output table2.csv
```

### Exporting to JSON
```sh
pdf-table-parser sample.pdf --export json --output output.json
```

## Development

### Running Tests
```sh
pytest tests/
```

### Code Formatting
```sh
black .
```

## Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b new-feature`)
3. Commit your changes (`git commit -m "Add new feature"`)
4. Push to the branch (`git push origin new-feature`)
5. Open a Pull Request

## License
This project is licensed under the **MIT License**.

