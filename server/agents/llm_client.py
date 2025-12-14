"""
LLM Client for Manus Built-in AI Services
Provides a Python interface to call the Manus LLM API from agent code.
"""

import os
import requests
from typing import List, Dict, Optional


class ManusLLMClient:
    """Client for interacting with Manus built-in LLM API."""
    
    def __init__(self):
        # Get credentials from environment (injected by Manus platform)
        self.api_url = os.getenv('BUILT_IN_FORGE_API_URL', 'https://api.manus.im')
        self.api_key = os.getenv('BUILT_IN_FORGE_API_KEY', '')
        
        if not self.api_key:
            raise ValueError("BUILT_IN_FORGE_API_KEY not found in environment")
        
        self.headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
    
    def invoke_llm(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Invoke the LLM with a list of messages.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            model: Optional model identifier
            temperature: Sampling temperature (0.0 to 2.0)
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated text response
        """
        endpoint = f"{self.api_url}/v1/chat/completions"
        
        payload = {
            "messages": messages,
            "temperature": temperature,
        }
        
        if model:
            payload["model"] = model
        if max_tokens:
            payload["max_tokens"] = max_tokens
        
        try:
            response = requests.post(
                endpoint,
                headers=self.headers,
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Extract the generated text from the response
            if 'choices' in data and len(data['choices']) > 0:
                return data['choices'][0]['message']['content']
            else:
                raise ValueError("Unexpected response format from LLM API")
                
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"LLM API request failed: {str(e)}")
    
    def generate_text(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7
    ) -> str:
        """
        Simple text generation from a prompt.
        
        Args:
            prompt: User prompt
            system_prompt: Optional system instruction
            temperature: Sampling temperature
            
        Returns:
            Generated text
        """
        messages = []
        
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        return self.invoke_llm(messages, temperature=temperature)
    
    def analyze_text(
        self,
        text: str,
        analysis_type: str = "general"
    ) -> str:
        """
        Analyze text using the LLM.
        
        Args:
            text: Text to analyze
            analysis_type: Type of analysis (general, sentiment, summary, etc.)
            
        Returns:
            Analysis result
        """
        system_prompts = {
            "general": "You are an expert text analyst. Provide a comprehensive analysis of the given text.",
            "sentiment": "You are a sentiment analysis expert. Analyze the sentiment and emotional tone of the text.",
            "summary": "You are a summarization expert. Provide a concise summary of the key points.",
            "code": "You are a code analysis expert. Analyze the code structure, quality, and potential improvements."
        }
        
        system_prompt = system_prompts.get(analysis_type, system_prompts["general"])
        
        return self.generate_text(
            prompt=text,
            system_prompt=system_prompt,
            temperature=0.3  # Lower temperature for analysis
        )
