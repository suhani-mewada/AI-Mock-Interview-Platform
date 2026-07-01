from flask import Flask, render_template, request, send_file, session
import os

from utils.resume_parser import extract_text
from utils.question_generator import generate_questions
from utils.evaluator import evaluate_answer
from database import get_latest_interview

from database import get_user_results
from pdf_report import generate_pdf
from auth_utils import login_required
from auth import auth


from database import (
    init_db,
    save_result,
    get_all_results,
    get_dashboard_stats
)

init_db()

app = Flask(__name__)
app.register_blueprint(auth)

app.secret_key = "ai_mock_interview_secret"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():

    stats = get_dashboard_stats()

    return render_template(
        "index.html",
        stats=stats
    )


@app.route("/history")
@login_required
def history():

    records = get_user_results(session["user_id"])

    return render_template(
        "history.html",
        records=records
    )


@app.route("/download_report")
def download_report():

    results = session.get("results")

    if not results:
        return "No interview report found."

    pdf_path = generate_pdf(
    filename="AI_Interview_Report.pdf",
    candidate_name=session.get("candidate_name", "Candidate"),
    overall=session.get("overall"),
    technical=session.get("technical"),
    communication=session.get("communication"),
    problem=session.get("problem"),
    results=session.get("results")
)

    return send_file(
        pdf_path,
        as_attachment=True,
        download_name="AI_Interview_Report.pdf"
    )


@app.route("/upload", methods=["POST"])
def upload():
    session["candidate_name"] = "Sona Mewada"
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

    while len(questions_list) < 5:
        questions_list.append(
            "Tell me about yourself."
        )

    questions_list = questions_list[:5]

    return render_template(
        "questions.html",
        questions=questions_list
    )

@app.route("/evaluate", methods=["POST"])
def evaluate():

    results = []
    total_score = 0

    technical = 0
    communication = 0
    problem_solving = 0

    for i in range(1, 6):

        question = request.form.get(f"question{i}")
        answer = request.form.get(f"answer{i}")

        evaluation = evaluate_answer(
            question,
            answer
        )

        score = evaluation.get("score", 7)

        total_score += score

        technical += evaluation.get("technical", 70)
        communication += evaluation.get("communication", 70)
        problem_solving += evaluation.get("problem_solving", 70)

        results.append({
            "question": question,
            "answer": answer,
            "evaluation": evaluation
        })
        print("Session after save:", dict(session))

        save_result(
            session["user_id"],
            question,
            answer,
            score,
            evaluation.get("feedback","")
        )

    overall_percentage = int((total_score / 50) * 100)

    technical = int(technical / 5)
    communication = int(communication / 5)
    problem_solving = int(problem_solving / 5)

    print(type(results))
    print(type(results[0]))
    print(type(results[0]["evaluation"]))
    print(results[0]["evaluation"])

    # Save current interview for PDF download
    session["results"] = results
    session["overall"] = overall_percentage
    session["technical"] = technical
    session["communication"] = communication
    session["problem"] = problem_solving
    session.modified = True

    print("Results in session:", session.get("results"))
    print("All session data:", dict(session))

    print("=" * 50)
    print("Session:", dict(session))
    print("=" * 50)

    return render_template(
        "result.html",
        evaluations=results,
        overall_score=overall_percentage,
        technical_score=technical,
        communication_score=communication,
        problem_score=problem_solving
    )

if __name__ == "__main__":
    app.run(debug=True)