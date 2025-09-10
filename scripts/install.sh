#!/bin/bash

# Define project name
PROJECT_NAME="pdf_table_parser"

# Define Python virtual environment directory
VENV_DIR=".venv"

echo "🚀 Setting up $PROJECT_NAME..."

# Check if Python3 is installed
if ! command -v python3 &>/dev/null; then
    echo "❌ Python3 is not installed. Please install Python3 and try again."
    exit 1
fi

# Create virtual environment if not exists
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv $VENV_DIR
else
    echo "✅ Virtual environment already exists."
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source $VENV_DIR/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Make CLI executable
echo "🔗 Making CLI executable..."
chmod +x pdf_table_parser/cli.py

# Create symbolic link for global access
echo "🔗 Creating global CLI shortcut..."
ln -sf "$(pwd)/pdf_table_parser/cli.py" /usr/local/bin/pdf-table-cli

# Verify installation
echo "✅ Installation complete!"
echo "🎯 Run the CLI tool using: pdf-table-cli <pdf-file>"
