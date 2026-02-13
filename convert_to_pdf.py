from fpdf import FPDF
import os


def create_sample_pdf():
    # Create a simple PDF from the sample text
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Read the sample text
    try:
        with open('test_data/sample_book.txt', 'r') as f:
            content = f.read()
        
            # Split into lines and add to PDF
        lines = content.split('\n')
        for line in lines:
            # Skip empty lines
            if line.strip():
                pdf.cell(0, 10, line)
                pdf.ln()

        # Save PDF
        pdf.output("sample_book.pdf")
        print("Created sample_book.pdf for testing")
    except FileNotFoundError:
        # Create a simple sample text if the file doesn't exist
        sample_text = """This is a sample PDF document for testing the AI project.
        
The AI project uses Ollama to query a vector database containing PDF content.
It extracts text from PDFs, stores it in a vector database, and then uses 
local language models to answer questions about the content.
        
Features:
- PDF text extraction
- Text chunking
- Vector database storage
- Local LLM querying with Ollama
- Interactive query interface
        
This sample demonstrates how the system works with real PDF content."""

        # Split into lines and add to PDF
        lines = sample_text.split('\n')
        for line in lines:
            # Skip empty lines
            if line.strip():
                pdf.cell(0, 10, line)
                pdf.ln()

        # Save PDF
        pdf.output("sample_book.pdf")
        print("Created sample_book.pdf for testing")


if __name__ == "__main__":
    create_sample_pdf()