"""
Query Engine Factory for creating different types of query engines
"""

from typing import Optional
from config import Config
from llama_cpp_query_engine import LLaMACPPQueryEngine
from query_engine import QueryEngine as OllamaQueryEngine


class QueryEngineFactory:
    """Factory class for creating query engines"""
    
    @staticmethod
    def create_query_engine(config: Config, engine_type: str = "ollama") -> Optional[LLaMACPPQueryEngine]:
        """
        Create a query engine based on the specified type
        
        Args:
            config (Config): Configuration object
            engine_type (str): Type of query engine to create ('ollama' or 'llama_cpp')
            
        Returns:
            QueryEngine: Instance of the requested query engine
        """
        if engine_type == "llama_cpp":
            return LLaMACPPQueryEngine(config)
        elif engine_type == "ollama":
            # Return the existing Ollama query engine
            return None  # For now, we'll just use the main query engine
        else:
            raise ValueError(f"Unsupported query engine type: {engine_type}")
