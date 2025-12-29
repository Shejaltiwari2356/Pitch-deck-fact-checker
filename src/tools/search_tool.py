import requests
import json
import os

class SearchTool:
    def __init__(self):
        self.api_key = os.getenv("SERPER_API_KEY")
        self.url = "https://google.serper.dev/search"

    def search(self, query):
        """Fetches live search snippets from Google."""
        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        payload = json.dumps({"q": query, "num": 5})
        
        try:
            response = requests.post(self.url, headers=headers, data=payload)
            response.raise_for_status()
            results = response.json()
            
            snippets = []
            for item in results.get('organic', []):
                snippets.append(f"Source: {item.get('link')}\nInfo: {item.get('snippet')}")
            
            return "\n\n".join(snippets) if snippets else "No results found."
        except Exception as e:
            return f"Search Error: {str(e)}"