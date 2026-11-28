import io
import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def generate_pdf_report(case_data):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()
    story = []

    facts = json.loads(case_data["facts_json"])
    triggered_rules = json.loads(case_data["triggered_rules"])
    category_label = case_data["category"].replace("_", " ").title()

    story.append(Paragraph("LegalAid - Consumer Rights Assessment Report", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"<b>Case ID:</b> #{case_data['case_id']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Consumer Name:</b> {case_data['user_name']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Category:</b> {category_label}", styles["Normal"]))
    story.append(Paragraph(f"<b>Date:</b> {case_data['created_at']}", styles["Normal"]))
    story.append(Spacer(1, 12))

    disclaimer_text = (
        "<b>Disclaimer:</b> This report provides preliminary legal guidance based on the "
        "Punjab Consumer Protection Act, 2005. It does not replace a licensed lawyer or "
        "constitute an official legal decision."
    )
    story.append(Paragraph(disclaimer_text, styles["Normal"]))
    story.append(Spacer(1, 16))

    story.append(Paragraph("1. Identified Legal Provisions & Guidance", styles["Heading2"]))
    if len(triggered_rules) == 0:
        story.append(Paragraph(
            "No specific violations were triggered based on your submitted answers.",
            styles["Normal"]
        ))
    else:
        for rule in triggered_rules:
            story.append(Paragraph(
                f"<b>{rule['conclusion']} ({rule['section']})</b>",
                styles["Heading3"]
            ))
            story.append(Paragraph(f"<b>Explanation:</b> {rule['explanation']}", styles["Normal"]))
            story.append(Paragraph(f"<b>Recommended Next Step:</b> {rule['next_step']}", styles["Normal"]))
            story.append(Spacer(1, 8))

    story.append(Spacer(1, 10))
    story.append(Paragraph("2. Evidence Checklist", styles["Heading2"]))
    evidence_items = []
    for rule in triggered_rules:
        for item in rule["evidence"]:
            if item not in evidence_items:
                evidence_items.append(item)

    if len(evidence_items) == 0:
        story.append(Paragraph("No specific documentary evidence required for this result.", styles["Normal"]))
    else:
        for item in evidence_items:
            story.append(Paragraph(f"- {item}", styles["Normal"]))

    story.append(Spacer(1, 14))
    story.append(Paragraph("3. System Reasoning (Explanation Trace)", styles["Heading2"]))
    if len(triggered_rules) == 0:
        story.append(Paragraph("No rules fired.", styles["Normal"]))
    else:
        for rule in triggered_rules:
            cond_parts = []
            for key, value in rule["conditions"].items():
                cond_parts.append(f"{key} = {value}")
            cond_text = ", ".join(cond_parts)
            story.append(Paragraph(
                f"<b>{rule['rule_id']}</b> ({rule['section']}) fired because: {cond_text}",
                styles["Normal"]
            ))
            story.append(Spacer(1, 4))

    story.append(Spacer(1, 14))
    story.append(Paragraph("4. Submitted Case Facts (Working Memory)", styles["Heading2"]))
    for key, value in facts.items():
        clean_key = key.replace("_", " ").title()
        story.append(Paragraph(f"- {clean_key}: {value}", styles["Normal"]))

    doc.build(story)
    buffer.seek(0)
    return buffer
