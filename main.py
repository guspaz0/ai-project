#!/usr/bin/env python3
"""
Main entry point for the PDF AI Assistant application.
This application processes PDF documents and allows querying their content using LLMs.
"""

import os
import sys
from pathlib import Path

# Import PDF_PATH at module level to avoid scope issues
try:
    from config import PDF_PATH
except ImportError as e:
    print(f"Error importing configuration: {e}")
    PDF_PATH = "sample_book.pdf"  # Default fallback


def setup_environment():
    """Setup the application environment"""
    print("Setting up PDF AI Assistant...")
    
    # Check if PDF file exists
    if not os.path.exists(PDF_PATH):
        print(f"Error: PDF file '{PDF_PATH}' not found.")
        print("Please ensure the PDF file exists or set PDF_PATH in .env file.")
        return False
    
    return True


def process_pdf():
    """Process the PDF file and store in vector database"""
    print("Processing PDF file...")
    
    try:
        # Import here to avoid early failures
        from pdf_processor import PDFProcessor
        from vector_db import VectorDB
        
        # Create PDF processor
        processor = PDFProcessor(PDF_PATH)
        
        # Process the PDF
        chunks = processor.process_pdf()
        print(f"Extracted {len(chunks)} text chunks from PDF")
        
        # Store in vector database
        vector_db = VectorDB()
        vector_db.store_chunks(chunks)
        print("Chunks stored in vector database successfully")
        
        return chunks
        
    except ImportError as e:
        print(f"Import error when processing PDF: {e}")
        return None
    except Exception as e:
        print(f"Error processing PDF: {str(e)}")
        return None


def query_pdf():
    """Allow querying the PDF content"""
    print("Starting query session...")
    
    try:
        # Import here to avoid early failures
        from query_engine import QueryEngine
        from vector_db import VectorDB
        
        # Create query engine
        query_engine = QueryEngine()
        
        while True:
            query = input("\nEnter your question about the PDF (or 'quit' to exit): ")
            
            if query.lower() in ['quit', 'exit']:
                break
            
            if not query.strip():
                continue
                
            # Get relevant chunks from vector database
            vector_db = VectorDB()
            relevant_chunks = vector_db.query(query, n_results=3)
            
            # Generate response using LLM
            response = query_engine.generate_response(query, relevant_chunks)
            
            print(f"\nResponse: {response}")
            
    except ImportError as e:
        print(f"Import error in query session: {e}")
    except Exception as e:
        print(f"Error in query session: {str(e)}")


def main():
    """Main application function"""
    if not setup_environment():
        return
    
    print("PDF AI Assistant")
    print("=" * 30)
    
    # Process PDF if not already processed
    try:
        # Import here to avoid early failures
        from vector_db import VectorDB
        
        vector_db = VectorDB()
        collection_info = vector_db.get_collection_info()
        if collection_info.get('ids') is None or len(collection_info['ids']) == 0:
            print("No existing data found. Processing PDF...")
            process_pdf()
        else:
            print(f"Found existing data with {len(collection_info['ids'])} chunks")
    except ImportError as e:
        print(f"Import error when checking database: {e}")
        # If there's an issue with the database import, try to process PDF anyway
        print("Processing PDF...")
        process_pdf()
    except Exception as e:
        # If there's an issue with the database, process the PDF
        print(f"Database error, processing PDF: {str(e)}")
        print("Processing PDF...")
        process_pdf()
    
    # Start interactive query session
    query_pdf()


if __name__ == "__main__":
    main()