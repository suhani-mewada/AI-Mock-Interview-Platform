from flask import Flask, render_template, request
import os

from utils.resume_parser import extract_text
from utils.question_generator import generate_questions
from utils.evaluator import evaluate_answer

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    if not file:
        return "No File Uploaded"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    resume_text = extract_text(filepath)

    questions = generate_questions(resume_text)

    questions_list = [
        q.strip()
        for q in questions.split("\n")
        if q.strip()
    ]

    return render_template(
        "questions.html",
        questions=questions_list
    )


@app.route("/evaluate", methods=["POST"])
def evaluate():

    results = []

    for i in range(1, 6):

        question = request.form.get(f"question{i}")
        answer = request.form.get(f"answer{i}")

        feedback = evaluate_answer(
            question,
            answer
        )

        results.append({
            "question": question,
            "answer": answer,
            "feedback": feedback
        })

    return render_template(
        "result.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)