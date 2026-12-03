
import os
import json
import re

from google import genai


def analyze_content(text):

    # Get API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API Key not found.")

    # Connect to Gemini
    client = genai.Client(api_key=api_key)

    # Analysis instructions
    prompt = f"""
You are the critical analysis assistant of VERITAS AI.

Analyze the following text carefully.

Return ONLY valid JSON with exactly these fields:

{{
    "main_claim": "string",
    "source_reference": ["list of mentioned sources"],
    "evidence": ["list of actual evidence presented in the text"],
    "misleading": ["list of potentially misleading expressions"],
    "missing": ["list of missing information"],
    "verification_status": "string",
    "explanation": "string"
}}

IMPORTANT RULES:

1. MAIN CLAIM:
Identify the main claim made by the text.

2. SOURCE REFERENCE:
Identify sources mentioned in the text.
For example: According to NASA.
A source reference is NOT evidence.

3. EVIDENCE:
Only identify actual evidence presented in the text.
Examples include:
- Specific research results.
- Statistical data with context.
- Concrete facts supporting the claim.

Do NOT classify these expressions as evidence:
- According to.
- Scientists say.
- Experts believe.
- A study suggests.

4. MISLEADING:
Identify exaggerated, emotional or absolute language.

5. MISSING:
Identify missing information such as:
- Study title.
- Author or institution.
- Publication date.
- Research methodology.
- Supporting data.
- Original source.

6. VERIFICATION STATUS:
You must use one of these descriptions:
- "Not independently verified"
- "Insufficient information"
- "Requires external verification"

Never claim that a statement is verified just because a source is mentioned.

7. EXPLANATION:
Explain the result in simple English.
Do not invent facts, sources or evidence.

TEXT TO ANALYZE:
{text}
"""

    # Generate response
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    # Clean possible Markdown formatting
    response_text = response.text.strip()

    response_text = re.sub(
        r"^```(?:json)?\s*",
        "",
        response_text
    )

    response_text = re.sub(
        r"\s*```$",
        "",
        response_text
    )

    # Convert JSON response
    result = json.loads(response_text)

    return {
        "main_claim": result.get("main_claim", ""),
        "source_reference": result.get("source_reference", []),
        "evidence": result.get("evidence", []),
        "misleading": result.get("misleading", []),
        "missing": result.get("missing", []),
        "verification_status": result.get(
            "verification_status",
            "Not independently verified"
        ),
        "explanation": result.get("explanation", "")
    }
