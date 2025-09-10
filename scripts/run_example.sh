#!/bin/bash

echo "Running PDF Table Parser example..."
python -m pdf_table_parser.cli examples/sample.pdf --export csv --output examples/output.csv
echo "Example completed. Check 'examples/output.csv'"
