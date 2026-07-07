import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


class PlannerAgent:
    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def plan(self, user_request):
        prompt = f"""
You are an expert real estate planner.

Convert the following user request into structured JSON.

User Request:
{user_request}

Return ONLY valid JSON.

Requirements:
- budget must be an integer (no $, commas, or text)
- property_type should be one word such as "apartment" or "house"

Return:

{{
  "budget": 800000,
  "location": "...",
  "property_type": "...",
  "constraints": [...],
  "search_strategy": "..."
}}
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
            ),
        )

        return json.loads(response.text)
