"""
ChromaDB configuration to disable telemetry
"""

import os

# Disable all ChromaDB telemetry related to OpenTelemetry
os.environ['CHROMA_TELEMETRY_ENABLED'] = 'False'
os.environ['OTEL_SDK_DISABLED'] = 'True'
os.environ['OTEL_EXPORTER_OTLP_ENABLED'] = 'False'
os.environ['OTEL_TRACES_EXPORTER'] = 'none'
os.environ['OTEL_METRICS_EXPORTER'] = 'none'
os.environ['OTEL_LOGS_EXPORTER'] = 'none'

# Import chromadb after setting environment variables
import chromadb
from chromadb import Client

def create_chroma_client():
    """Create a ChromaDB client with telemetry disabled"""
    try:
        # First try local ChromaDB instance
        client = chromadb.Client()
        print("Connected to local ChromaDB successfully (telemetry disabled)")
        return client
    except Exception as e:
        print(f"Failed to connect to local ChromaDB: {str(e)}")
        print("Trying remote connection...")
        try:
            # Fallback to remote connection
            client = chromadb.HttpClient(host="localhost", port=8001)
            print("Connected to remote ChromaDB successfully (telemetry disabled)")
            return client
        except Exception as e2:
            raise Exception(f"Failed to connect to ChromaDB: {str(e2)}")