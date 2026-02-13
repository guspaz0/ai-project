"""
LLaMA.cpp Query Engine for local LLM inference
"""

import requests
import json
from typing import Dict, Any, List
from config import Config

class LLaMACPPQueryEngine:
    """Query engine that uses llama.cpp API for local LLM inference"""
    
    def __init__(self, config: Config):
        self.config = config
        # Using the v1/completions endpoint for llama.cpp
        self.api_url = f"{config.LLAMA_CPP_HOST}/v1/completions"
    
    def query(self, prompt: str, max_tokens: int = 512, temperature: float = 0.7, top_p: float = 0.9, frequency_penalty: float = 0.0, presence_penalty: float = 0.0) -> str:
        """
        Send a query to the llama.cpp API
        
        Args:
            prompt (str): The prompt to send to the model
            max_tokens (int): Maximum number of tokens to generate
            temperature (float): Sampling temperature
            top_p (float): Top-p sampling
            frequency_penalty (float): Frequency penalty
            presence_penalty (float): Presence penalty
            
        Returns:
            str: The generated response
        """
        try:
            # Construct the payload properly for llama.cpp API
            payload = {
                "prompt": prompt,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "top_p": top_p,
                "frequency_penalty": frequency_penalty,
                "presence_penalty": presence_penalty,
                "stream": False
            }
            
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=300  # 5 minute timeout for long generation
            )
            
            if response.status_code == 200:
                result = response.json()
                # Handle both possible response formats
                if 'choices' in result and len(result['choices']) > 0:
                    choice = result['choices'][0]
                    if 'text' in choice:
                        return choice['text']
                    elif 'message' in choice and 'content' in choice['message']:
                        return choice['message']['content']
                return result.get('content', '')
            else:
                raise Exception(f"API request failed with status {response.status_code}: {response.text}")
                
        except Exception as e:
            raise Exception(f"Error querying llama.cpp API: {str(e)}")
    
    def query_with_context(self, context: str, question: str) -> str:
        """
        Query with context from vector database
        
        Args:
            context (str): Retrieved context from vector DB
            question (str): User question
            
        Returns:
            str: Generated response with context
        """
        prompt = f"""
Context: {context}

Question: {question}

Answer the question based on the context above. If the context doesn't contain the answer, say "I don't have enough information to answer this question."
"""
        return self.query(prompt)
    
    def query_multiple(self, prompts: List[str]) -> List[str]:
        """
        Query multiple prompts sequentially
        
        Args:
            prompts (List[str]): List of prompts to query
            
        Returns:
            List[str]: List of responses
        """
        return [self.query(prompt) for prompt in prompts]
    
    def is_model_ready(self) -> bool:
        """
        Check if the llama.cpp model is ready to serve requests
        
        Returns:
            bool: True if model is ready, False otherwise
        """
        try:
            response = requests.get(f"{self.config.LLAMA_CPP_HOST}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
