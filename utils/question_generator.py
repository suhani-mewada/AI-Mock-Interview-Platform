from google import genai
import time
import os 

from dotenv import load_dotenv

load_dotenv()

print("API KEY =", os.getenv("GEMINI_API_KEY"))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_questions(resume_text):

    prompt = f"""
    Generate exactly 5 interview questions.

    Return only questions.
    One question per line.
    No explanations.
    No bullets.
    No markdown.

    Resume:
    {resume_text}

    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:
            print(f"Attempt {attempt+1} failed:", e)

            if attempt < 2:
                time.sleep(5)

    return """
1. Explain OOP concepts and their advantages.
2. What is the difference between Python and C++?
3. Explain SQL JOIN with an example.
4. What is Machine Learning and where is it used?
5. Explain frontend and backend development.
"""