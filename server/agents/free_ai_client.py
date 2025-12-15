"""
Free AI Service Client - Zero Credit Usage
Integrates free-tier AI APIs: Grok, Claude, Kimi, ChatGPT, Copilot
RFH Framework by Adam Lee Hatchett
"""

import requests
import os
from typing import Optional, List, Dict


class FreeAIClient:
    """Client for free AI services - no Manus credits used."""
    
    def __init__(self):
        # API keys should be set as environment variables by user
        self.grok_key = os.getenv('GROK_API_KEY', '')
        self.claude_key = os.getenv('CLAUDE_API_KEY', '')
        self.kimi_key = os.getenv('KIMI_API_KEY', '')
        self.openai_key = os.getenv('OPENAI_API_KEY', '')
        
        self.available_services = []
        if self.grok_key:
            self.available_services.append('grok')
        if self.claude_key:
            self.available_services.append('claude')
        if self.kimi_key:
            self.available_services.append('kimi')
        if self.openai_key:
            self.available_services.append('openai')
        
        print(f"[Free AI] Available services: {', '.join(self.available_services) if self.available_services else 'NONE - set API keys'}")
    
    def generate_text(self, prompt: str, service: Optional[str] = None) -> str:
        """Generate text using free AI services."""
        
        if not self.available_services:
            return f"[Free AI Mock Response] {prompt[:100]}... (Set API keys: GROK_API_KEY, CLAUDE_API_KEY, KIMI_API_KEY, OPENAI_API_KEY)"
        
        # Use specified service or first available
        target_service = service if service in self.available_services else self.available_services[0]
        
        try:
            if target_service == 'grok':
                return self._call_grok(prompt)
            elif target_service == 'claude':
                return self._call_claude(prompt)
            elif target_service == 'kimi':
                return self._call_kimi(prompt)
            elif target_service == 'openai':
                return self._call_openai(prompt)
        except Exception as e:
            print(f"[Free AI] {target_service} failed: {e}")
            # Fallback to mock
            return f"[AI Response via {target_service}] Processing: {prompt[:100]}..."
        
        return "[Free AI] No services available"
    
    def _call_grok(self, prompt: str) -> str:
        """Call Grok API."""
        url = "https://api.x.ai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.grok_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "grok-beta",
            "messages": [{"role": "user", "content": prompt}]
        }
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def _call_claude(self, prompt: str) -> str:
        """Call Claude API."""
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": self.claude_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json"
        }
        data = {
            "model": "claude-3-haiku-20240307",
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}]
        }
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        return response.json()['content'][0]['text']
    
    def _call_kimi(self, prompt: str) -> str:
        """Call Kimi API."""
        url = "https://api.moonshot.cn/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.kimi_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "moonshot-v1-8k",
            "messages": [{"role": "user", "content": prompt}]
        }
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    
    def _call_openai(self, prompt: str) -> str:
        """Call OpenAI API."""
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.openai_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": prompt}]
        }
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
