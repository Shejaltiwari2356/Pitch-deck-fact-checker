import os
import json
from google import genai

class AnalyzerAgent:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_id = "gemini-2.0-flash"

    def get_claims(self, text):
        """
        Greedy Extraction: Finds every verifiable fact in the text
        by categorizing them into logical buckets.
        """
        print("🧠 Analyzer is performing an exhaustive data scan...")
        
        # We use a more aggressive prompt to stop the LLM from being lazy
        prompt = f"""
        You are a meticulous Forensic Auditor. Extract EVERY SINGLE verifiable factual claim from the text below. 
        Do not summarize. Do not skip data points found in the later parts of the text.

        CATEGORIES TO EXTRACT:
        1. Founding/Historical Facts (Dates, Founders, Original Ideas) [cite: 35, 36, 37]
        2. Market & Scale (Number of Cities, Countries, Market Size) 
        3. Financials (Revenue, Funding, Specific App Prices) [cite: 36, 119]
        4. Leadership (Current CEO, Board members) [cite: 39, 40, 41]

        TEXT:
        {text}

        OUTPUT FORMAT:
        Return ONLY a JSON list of strings. Extract as many as you find (up to 15).
        Example: ["Founded in 2009", "Operates in 70 countries", "CEO is Dara Khosrowshahi"]
        """

        try:
            response = self.client.models.generate_content(
                model=self.model_id, 
                contents=prompt
            )
            
            clean_text = response.text.strip()
            if "```json" in clean_text:
                clean_text = clean_text.split("```json")[1].split("```")[0].strip()

            claims = json.loads(clean_text)
            # We filter for length to ensure we get 'Atoms of Truth'
            return [c for c in claims if len(c) > 10] 
        except Exception as e:
            print(f"❌ Extraction Error: {e}")
            return []