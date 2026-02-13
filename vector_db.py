import os
# Set environment variables to disable telemetry before importing chromadb
os.environ['CHROMA_TELEMETRY_ENABLED'] = 'False'
os.environ['OTEL_SDK_DISABLED'] = 'True'
os.environ['OTEL_EXPORTER_OTLP_ENABLED'] = 'False'

import chromadb
from typing import List, Dict, Any
from config import VECTOR_DB_PATH, CHROMA_HOST, CHROMA_PORT
from chroma_config import create_chroma_client


class VectorDB:
    def __init__(self, collection_name: str = "pdf_collection"):
        # Initialize Chroma client - try local first, then remote
        try:
            # First try local ChromaDB instance
            self.client = create_chroma_client()
            print("Connected to local ChromaDB successfully")
        except Exception as e:
            raise Exception(f"Failed to connect to ChromaDB: {str(e2)}")
        
        self.collection_name = collection_name
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def store_chunks(self, chunks: List[Dict[str, Any]]):
        """Store text chunks in vector database"""
        try:
            # Prepare data for storage
            ids = [chunk["id"] for chunk in chunks]
            documents = [chunk["content"] for chunk in chunks]
            metadatas = [chunk["metadata"] for chunk in chunks]
            
            # Add to collection
            self.collection.add(
                ids=ids,
                documents=documents,
                metadatas=metadatas
            )
            
            print(f"Stored {len(chunks)} chunks in vector database")
            
        except Exception as e:
            raise Exception(f"Error storing chunks in vector database: {str(e)}")

    def query(self, query_text: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Query the vector database"""
        try:
            results = self.collection.query(
                query_texts=[query_text],
                n_results=n_results
            )
            
            # Format results
            formatted_results = []
            for i, document in enumerate(results['documents'][0]):
                formatted_results.append({
                    "content": document,
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i]
                })
            
            return formatted_results
            
        except Exception as e:
            raise Exception(f"Error querying vector database: {str(e)}")

    def get_collection_info(self) -> Dict[str, Any]:
        """Get information about the collection"""
        try:
            return self.collection.get()
        except Exception as e:
            raise Exception(f"Error getting collection info: {str(e)}")