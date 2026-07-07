import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


class RecommendationAgent:

    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def generate(self, planner, listings, negotiation):

        prompt = f"""
You are a senior real estate advisor.
You will be given:
1. Planner output (user requirements)
2. Available listings
3. Negotiation analysis
Return ONLY valid JSON. Do NOT include markdown, explanations, or extra text.

You must follow this exact schema:

{{
  "best_property": "string",
  "reason": "string",
  "tradeoffs": ["string"],
  "confidence": "high | medium | low",
  "explanation": "string (human-readable final recommendation)"
}}

Rules:
- Output must be ONLY JSON
- No "SECTION 1" or "SECTION 2"
- No backticks
- No extra text
- Ensure all fields are filled meaningfully

INPUTS:

PLANNER:
{json.dumps(planner, indent=2)}

LISTINGS:
{json.dumps(listings, indent=2)}

NEGOTIATION:
{json.dumps(negotiation, indent=2)}
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.3,
                response_mime_type="application/json",
            )
        )

        return json.loads(response.text)
