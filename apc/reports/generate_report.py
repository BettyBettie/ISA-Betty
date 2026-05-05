import json
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(report_json_path, output_pdf):

    with open(report_json_path) as f:
        data = json.load(f)

    doc = SimpleDocTemplate(output_pdf)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("ISA Project Report", styles["Title"]))
    content.append(Spacer(1, 12))

    meta = data["run_metadata"]

    content.append(Paragraph(f"Final Score: {meta['final_percentage']}%", styles["Normal"]))
    content.append(Paragraph(f"Timestamp: {meta['timestamp']}", styles["Normal"]))
    content.append(Spacer(1, 12))

    for r in data["results"]:
        content.append(Paragraph(
            f"{r['test_case']} → {r['score']['percentage']}%",
            styles["Normal"]
        ))

    os.makedirs(os.path.dirname(output_pdf), exist_ok=True)

    doc.build(content)

    print(f"PDF saved: {output_pdf}")