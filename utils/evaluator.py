from google import genai
import time

client = genai.Client(
    api_key="GEMINI KEY"
)

def evaluate_answer(question, answer):

    prompt = f"""
    Evaluate the following interview answer.

    Question:
    {question}

    Answer:
    {answer}

    Give:
    Score out of 10
    Strengths
    Improvements
    """

    for attempt in range(3):
        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:

            print("Gemini Error:", e)

            if attempt < 2:
                time.sleep(5)

    return "Evaluation unavailable"