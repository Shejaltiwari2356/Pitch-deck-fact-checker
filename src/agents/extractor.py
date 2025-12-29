from google import genai
import os

class ExtractorAgent:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_id = "gemini-2.0-flash"

    def get_claims(self, text):
        """Extracts verifiable claims from the pitch deck text."""
        prompt = f"""
        Extract the 3 most important factual claims (market size, dates, growth numbers, etc.) from this pitch deck.
        Text: {text[:8000]}
        
        Output only a numbered list of claims.
        """
        response = self.client.models.generate_content(model=self.model_id, contents=prompt)
        return [c.strip() for c in response.text.split('\n') if c.strip() and c[0].isdigit()]