from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime

def generate_pdf_report(text, label, confidence, guideline_score, credibility, keywords, source="Manual/Input"):
    filename = "medical_misinformation_report.pdf"

    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    x, y = 40, height - 50

    # Header
    c.setFillColor(colors.blue)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, "🩺 Medical Misinformation Analysis Report")
    c.setFillColor(colors.black)
    y -= 30

    # Date
    c.setFont("Helvetica", 10)
    c.drawString(x, y, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    y -= 20

    # Source
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, f"Source: {source}")
    y -= 20

    # Analyzed Text
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Analyzed Text:")
    y -= 15

    c.setFont("Helvetica", 10)
    for line in text[:700].split("\n"):  # limit length
        c.drawString(x, y, line[:120])
        y -= 12

    y -= 10

    # Results Section
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Results:")
    y -= 20

    c.setFont("Helvetica", 11)
    c.drawString(x, y, f"🧠 Prediction: {label.upper()}")
    y -= 15
    c.drawString(x, y, f"🤖 Confidence: {round(confidence, 3)}")
    y -= 15
    c.drawString(x, y, f"📌 Guideline Alignment: {guideline_score}")
    y -= 15
    c.drawString(x, y, f"🔐 Credibility Score: {credibility}")
    y -= 25

    # Keywords
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "🔎 Medical Keywords Found:")
    y -= 15

    c.setFont("Helvetica", 10)
    c.drawString(x, y, ", ".join(keywords))
    y -= 40

    # Footer
    c.setFillColor(colors.gray)
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(x, 20, "Ethical AI Medical Misinformation Detector © 2025")
    
    c.save()
    return filename
