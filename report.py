from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO

def generate_report_pdf_bytes(username, file_name, ats_score, verdict, role, matched, missing):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("CareerPilot AI Report", styles["Title"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"User: {username}", styles["BodyText"]))
    story.append(Paragraph(f"File: {file_name}", styles["BodyText"]))
    story.append(Paragraph(f"ATS Score: {ats_score}%", styles["BodyText"]))
    story.append(Paragraph(f"Verdict: {verdict}", styles["BodyText"]))
    story.append(Paragraph(f"Recommended Role: {role}", styles["BodyText"]))
    story.append(Paragraph(f"Matched Skills: {', '.join(matched) if matched else 'None'}", styles["BodyText"]))
    story.append(Paragraph(f"Missing Skills: {', '.join(missing) if missing else 'None'}", styles["BodyText"]))

    doc.build(story)
    pdf = buffer.getvalue()
    buffer.close()
    return pdf