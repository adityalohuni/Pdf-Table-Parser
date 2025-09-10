from setuptools import setup, find_packages

setup(
    name="pdf-table-parser",
    version="1.0.0",
    description="CLI tool to extract tables from PDF, filter, merge/split and export to CSV/JSON.",
    author="Aditya Lohuni",
    author_email="adityalohuni@gmail.com",
    packages=find_packages(),
    install_requires=[
        "pdfplumber",
        "pandas",
        "camelot-py[cv]",
        "openpyxl",
        "argparse",
    ],
    entry_points={
        "console_scripts": [
            "pdf-table-parser = pdf_table_parser:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
)
