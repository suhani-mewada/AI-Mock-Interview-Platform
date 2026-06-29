from google import genai
import time
import json
import re
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def evaluate_answer(question, answer):

    prompt = f"""
You are an experienced technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer.

Return ONLY valid JSON.

Format:

{{
    "score": 8,
    "technical": 80,
    "communication": 75,
    "problem_solving": 85,
    "strengths": [
        "..."
    ],
    "improvements": [
        "..."
    ],
    "feedback": "..."
}}

Rules:

- Score between 1 and 10
- Technical between 0 and 100
- Communication between 0 and 100
- Problem Solving between 0 and 100
- Mention specific technical points
- Be concise
- Return ONLY JSON
- Do not use markdown
"""

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()

            # Remove ```json if Gemini returns markdown
            text = re.sub(r"^```json\s*", "", text)
            text = re.sub(r"^```\s*", "", text)
            text = re.sub(r"\s*```$", "", text)

            data = json.loads(text)

            # Default values
            data.setdefault("score", 7)
            data.setdefault("technical", 70)
            data.setdefault("communication", 70)
            data.setdefault("problem_solving", 70)
            data.setdefault("strengths", [])
            data.setdefault("improvements", [])
            data.setdefault("feedback", "")

            # Validation
            data["score"] = max(1, min(10, int(data["score"])))
            data["technical"] = max(0, min(100, int(data["technical"])))
            data["communication"] = max(0, min(100, int(data["communication"])))
            data["problem_solving"] = max(0, min(100, int(data["problem_solving"])))

            return data

        except Exception as e:
            print("=" * 70)
            print("Gemini Error:", e)
            print("=" * 70)

            if attempt < 2:
                time.sleep(5)

                
    return {
        "score": 7,
        "technical": 70,
        "communication": 70,
        "problem_solving": 70,
        "strengths": [
            "Unable to evaluate automatically."
        ],
        "improvements": [
            "Please try again."
        ],
        "feedback": "Evaluation service is temporarily unavailable."
    }