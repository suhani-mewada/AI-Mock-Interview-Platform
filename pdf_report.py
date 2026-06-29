from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
import os

def generate_pdf(
    filename,
    candidate_name,
    overall,
    technical,
    communication,
    problem,
    results
):

    base_dir = os.path.dirname(os.path.abspath(__file__))

    reports_dir = os.path.join(base_dir, "reports")
    os.makedirs(reports_dir, exist_ok=True)

    pdf_path = os.path.join(reports_dir, filename)

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    story = []

    # Title
    story.append(Paragraph("<b>AI Mock Interview Report</b>", styles["Title"]))
    story.append(Spacer(1, 20))

    # Candidate Details
    story.append(Paragraph(f"<b>Candidate:</b> {candidate_name}", styles["Normal"]))
    story.append(Paragraph(f"<b>Overall Score:</b> {overall}%", styles["Normal"]))
    story.append(Paragraph(f"<b>Technical Skills:</b> {technical}%", styles["Normal"]))
    story.append(Paragraph(f"<b>Communication:</b> {communication}%", styles["Normal"]))
    story.append(Paragraph(f"<b>Problem Solving:</b> {problem}%", styles["Normal"]))

    story.append(Spacer(1, 20))

    # Questions
    for i, item in enumerate(results, start=1):

        story.append(
            Paragraph(
                f"<b>Question {i}</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Question:</b> {item['question']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Answer:</b> {item['answer']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Score:</b> {item['evaluation']['score']}/10",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Feedback:</b> {item['evaluation']['feedback']}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 15))

    doc.build(story)

    return pdf_path