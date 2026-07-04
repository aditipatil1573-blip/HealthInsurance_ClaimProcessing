from reportlab.platypus import *

def generate_report(data):

    doc = SimpleDocTemplate("claim_report.pdf")

    elements = []

    elements.append(
        Paragraph(
            "Claim Processing Report",
            getSampleStyleSheet()["Title"]
        )
    )

    elements.append(
        Paragraph(
            str(data),
            getSampleStyleSheet()["BodyText"]
        )
    )

    doc.build(elements)

    return "claim_report.pdf"