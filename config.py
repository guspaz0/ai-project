import os
from dotenv import load_dotenv

load_dotenv()

# Configuration for the PDF AI project
PDF_PATH = os.getenv("PDF_PATH", "sample_book.pdf")
VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "vector_db")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:4b")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
CHROMA_PORT = int(os.getenv("CHROMA_PORT", "8001"))
LLAMA_CPP_HOST = os.getenv("LLAMA_CPP_HOST", "http://localhost:12434")
CHROMA_TELEMETRY_ENABLED = os.getenv("CHROMA_TELEMETRY_ENABLED", "False")
