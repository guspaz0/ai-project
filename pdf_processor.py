import pdfplumber
import re
from typing import List, Dict, Any


class PDFProcessor:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
    
    def extract_text(self) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
        
        return text
    
    def split_text_into_chunks(self, text: str, chunk_size: int = 1000) -> List[str]:
        """Split text into manageable chunks"""
        # Split by paragraphs first
        paragraphs = text.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for paragraph in paragraphs:
            if len(current_chunk) + len(paragraph) < chunk_size:
                current_chunk += paragraph + "\n\n"
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = paragraph + "\n\n"
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def process_pdf(self) -> List[Dict[str, Any]]:
        """Process PDF and return list of chunks with metadata"""
        try:
            text = self.extract_text()
            chunks = self.split_text_into_chunks(text)
            
            # Create list of dictionaries with chunk content and metadata
            processed_chunks = []
            for i, chunk in enumerate(chunks):
                processed_chunks.append({
                    "id": f"chunk_{i}",
                    "content": chunk,
                    "metadata": {
                        "source": self.pdf_path,
                        "chunk_number": i,
                        "word_count": len(chunk.split())
                    }
                })
            
            return processed_chunks
        except Exception as e:
            raise Exception(f"Error processing PDF: {str(e)}")
