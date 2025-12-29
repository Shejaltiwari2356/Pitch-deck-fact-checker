import os
from google import genai

class Judge:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model_id = "gemini-2.0-flash"

    def give_verdict(self, claim, evidence):
        print(f"⚖️ Judge is reviewing evidence for: {claim[:50]}...")
        
        prompt = f"""
        You are an expert Fact-Checker. 
        CLAIM: {claim}
        GATHERED EVIDENCE: {evidence}

        TASK:
        1. Give a Verdict: VERIFIED, INACCURATE, or UNVERIFIABLE.
        2. Give a 2-sentence reasoning.
        3. List specific source links.
        """
        response = self.client.models.generate_content(model=self.model_id, contents=prompt)
        
        # Fallback if LLM fails to generate
        if not response.text:
            return f"VERDICT: UNVERIFIABLE\nREASONING: The AI judge was unable to process the evidence for this claim."
            
        return response.text