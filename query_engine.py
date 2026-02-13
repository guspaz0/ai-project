import requests
import json
from typing import List, Dict, Any
from config import OLLAMA_MODEL, OLLAMA_HOST, LLAMA_CPP_HOST


class QueryEngine:
    def __init__(self):
        self.ollama_host = OLLAMA_HOST
        self.model = OLLAMA_MODEL
        self.llama_cpp_host = LLAMA_CPP_HOST
    
    def generate_response(self, query: str, context: List[Dict[str, Any]]) -> str:
        """Generate a response using the local LLM with provided context"""
        # Format context
        context_text = "\n\n".join([item["content"] for item in context])
        
        # Create prompt
        prompt = f"""
        Eres un asistente de IA que contesta a preguntas en el contenido de un documento PDF.
        Usa el siguiente contexto para responder las preguntas y no uses otra fuente
        
        Contexto:
        {context_text}
        
        Pregunta: {query}
        
        Respuesta:
        """
        try:
            # Try llama.cpp first
            try:
                provider = input(f"Choose provider:\t 0 = ollama, \t 1 = llama_cpp\t -> ")
                if provider == "0": 
                    raise
                response = self._query_llama_cpp(prompt)
                return response
            except:
                # Fall back to Ollama
                payload = {
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
                
                response = requests.post(
                    f"{self.ollama_host}/api/generate",
                    json=payload,
                    timeout=300
                )
                
                if response.status_code == 200:
                    try:
                        result = response.json()
                        if 'response' in result:
                            return result['response']
                        elif 'message' in result and 'content' in result['message']:
                            return result['message']['content']
                        else:
                            return str(result)
                    except json.JSONDecodeError:
                        return response.text
                else:
                    error_text = response.text if response.text else f"HTTP {response.status_code}"
                    raise Exception(f"Ollama API error: {response.status_code} - {error_text}")
                
        except requests.exceptions.ConnectionError:
            raise Exception(f"Failed to connect to any LLM service. Make sure Ollama is running at {self.ollama_host} or llama.cpp is running at {self.llama_cpp_host}")
        except Exception as e:
            raise Exception(f"Error generating response: {str(e)}")
    
    def _query_llama_cpp(self, prompt: str) -> str:
        """Query the llama.cpp API directly"""
        # Using the correct endpoint for llama.cpp
        api_url = f"{self.llama_cpp_host}/v1/completions"
        
        payload = {
            "prompt": prompt,
            "max_tokens": 1024,
            "temperature": 0.7,
            "top_p": 0.9,
            "frequency_penalty": 0.0,
            "presence_penalty": 0.0,
            "stream": False,
            "model": "gemma-3-4b-it-Q4_K_M"
        }
        
        response = requests.post(
            api_url,
            json=payload,
            timeout=300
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
            print(f'Error from llama.cpp API: {response.text}')
            raise Exception(f"llama.cpp API error: {response.status_code} - {response.text}")

