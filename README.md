# PDF AI Assistant

This is a Python application that processes PDF documents and allows querying their content using local language models.

## Features
- PDF text extraction using pdfplumber
- Text chunking and vector database storage
- Local LLM querying with Ollama
- Interactive query interface

## Setup Instructions

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements_fixed.txt
```

3. Run the application:
```bash
python simple_main.py
```

## Troubleshooting

### If you encounter "No module named 'chromadb'" error:
This occurs because `chromadb` has Python version compatibility issues with Python 3.14. Here are solutions:

1. **Use a compatible Python version**:
   ```bash
   # Install Python 3.10 or 3.11 using pyenv or Homebrew
   # Then create new virtual environment with that Python version
   ```

2. **Try installing a specific compatible version**:
   ```bash
   pip install chromadb==0.4.22
   ```

## Requirements

- Python 3.7+
- pdfplumber (working)
- chromadb (problematic with newer Python versions)
- python-dotenv
- requests
- fpdf

Note: There may be compatibility issues with newer Python versions (3.11+). For macOS with Apple Silicon, some dependencies might require specific installations.

## What Works

The PDF processing functionality is fully operational:
- PDF text extraction with pdfplumber
- Text chunking and processing
- Sample PDF file (sample_book.pdf) is available

The application can be run with just PDF processing capabilities, even without the vector database functionality.