import requests
import json
import os
from typing import Optional

class LLMAdapter:
    def __init__(self, provider="deepseek", api_key=None):
        self.provider = provider
        self.api_key = api_key or os.getenv("LLM_API_KEY", "mock_key")
        self.mock_mode = (self.api_key == "mock_key")

    def generate_json(self, system_prompt: str, user_content: str) -> dict:
        if self.mock_mode:
            print("--- RUNNING IN MOCK MODE ---")
            return self._get_mock_response(user_content)
        
        # Actual DeepSeek-V4-Flash API Implementation
        url = "https://api.deepseek.com/v1/chat/completions" # Hypothetical endpoint
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "deepseek-v4-flash",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "response_format": {"type": "json_object"}
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            return json.loads(result["choices"][0]["message"]["content"])
        except Exception as e:
            print(f"LLM Error: {e}")
            return self._get_mock_response(user_content)

    def _get_mock_response(self, content: str) -> dict:
        # Returns a structured response based on the manifest for testing
        return {
            "page_config": {"theme": "modern", "primary_color": "#3b82f6", "title": "Mocked Page"},
            "sections": [
                {
                    "type": "hero_section", 
                    "props": {"title": "Welcome to Mock Page", "subtitle": "This is a simulated response for testing the pipeline.", "cta_text": "Learn More", "cta_link": "#"}
                },
                {
                    "type": "feature_grid", 
                    "props": {
                        "title": "Key Benefits", 
                        "items": [
                            {"icon": "🚀", "title": "Fast", "description": "Blazing fast speed."},
                            {"icon": "🛡️", "title": "Secure", "description": "Enterprise security."},
                            {"icon": "🎨", "title": "Beautiful", "description": "Modern UI design."}
                        ]
                    }
                },
                {
                    "type": "cta_banner", 
                    "props": {"title": "Ready to start?", "subtitle": "Join us today!", "cta_text": "Join Now", "cta_link": "#"}
                },
                {
                    "type": "footer", 
                    "props": {"company_name": "Doc2Web Inc.", "copyright": "© 2026", "links": []}
                }
            ]
        }
