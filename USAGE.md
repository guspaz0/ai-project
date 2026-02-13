# PDF AI Assistant - Usage Guide

## Prerequisites

1. **Python 3.7+** installed
2. **Ollama** or **llama.cpp** running locally
3. A PDF file to process (defaults to `sample_book.pdf`)

## Setup Instructions

### 1. Create Virtual Environment
```bash
python3 -m venv venv
source venv_fixed/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements_fixed.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
```

Edit `.env` to configure your settings:
```env
PDF_PATH=your_document.pdf
OLLAMA_MODEL=llama3
OLLAMA_HOST=http://localhost:11434
LLAMA_CPP_HOST=http://localhost:12437
CHROMA_HOST=localhost
CHROMA_PORT=8001
```

## Running the Application

### Start Ollama (if using Ollama)
```bash
# Download and run Ollama
ollama pull llama3
```

### Run the Application
```bash
python main.py
```

## Application Workflow

1. **Initialization**: Application checks if PDF exists and loads configuration
2. **PDF Processing**: 
   - Extracts text from PDF using pdfplumber
   - Splits text into manageable chunks
   - Stores chunks in vector database (ChromaDB)
3. **Query Mode**: 
   - Interactive CLI for asking questions
   - Retrieves relevant chunks from vector database
   - Sends query with context to LLM
   - Displays response

## Example Usage

```
PDF AI Assistant
==============================
No existing data found. Processing PDF...
Processing PDF file...
Extracted 15 text chunks from PDF
Chunks stored in vector database successfully

Starting query session...

Enter your question about the PDF (or 'quit' to exit): What is the main topic of this document?
Response: The main topic of this document is ...

Enter your question about the PDF (or 'quit' to exit): quit
```

## Troubleshooting

### Common Issues

1. **PDF Not Found**: 
   - Ensure `PDF_PATH` in `.env` points to a valid PDF file
   - Place your PDF in the project directory

2. **LLM Connection Issues**:
   - Make sure Ollama or llama.cpp is running
   - Verify `OLLAMA_HOST` or `LLAMA_CPP_HOST` in `.env`

3. **Dependencies Issues**:
   - Reinstall dependencies in virtual environment
   - Use `pip install -r requirements_fixed.txt`

### Environment Variables

- `PDF_PATH`: Path to your PDF document
- `OLLAMA_MODEL`: LLM model name (e.g., `llama3`, `gemma3:4b`)
- `OLLAMA_HOST`: Ollama API endpoint
- `LLAMA_CPP_HOST`: llama.cpp API endpoint
- `CHROMA_HOST` and `CHROMA_PORT`: Vector database settings