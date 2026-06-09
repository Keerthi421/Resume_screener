"""Export reports as CSV and PDF."""

import io
import pandas as pd
from typing import List, Dict, Any


def generate_csv_report(candidates: List[Dict[str, Any]]) -> bytes:
    """Generate a CSV report of candidate rankings."""
    rows = []
    for c in candidates:
        rows.append({
            "Rank": c.get("rank", ""),
            "Candidate": c.get("name", ""),
            "Match Score": c.get("match_score", 0),
            "ATS Score": c.get("ats_score", 0),
            "Overall Score": c.get("overall_score", 0),
            "Matched Skills": ", ".join(sorted(c.get("matched_skills", []))),
            "Missing Skills": ", ".join(sorted(c.get("missing_skills", []))),
            "Recommendation": "; ".join(c.get("recommendations", [])),
        })

    df = pd.DataFrame(rows)
    buffer = io.BytesIO()
    df.to_csv(buffer, index=False)
    return buffer.getvalue()


def generate_pdf_report(candidates: List[Dict[str, Any]]) -> bytes:
    """Generate a PDF report of candidate rankings using ReportLab."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.units import inch
    from reportlab.platypus import (
        SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    )
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5 * inch)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle(
        'CustomTitle', parent=styles['Title'],
        fontSize=18, spaceAfter=20, textColor=colors.HexColor("#4F46E5"),
    )
    elements.append(Paragraph("Resume Screening Report", title_style))
    elements.append(Spacer(1, 12))

    # Summary
    elements.append(Paragraph(
        f"Total Candidates Analyzed: {len(candidates)}",
        styles['Normal'],
    ))
    elements.append(Spacer(1, 20))

    # Ranking table
    header = ["Rank", "Candidate", "Match %", "ATS Score", "Overall"]
    data = [header]
    for c in candidates:
        data.append([
            str(c.get("rank", "")),
            c.get("name", "")[:25],
            f"{c.get('match_score', 0)}%",
            f"{c.get('ats_score', 0)}/100",
            f"{c.get('overall_score', 0)}%",
        ])

    table = Table(data, colWidths=[0.6 * inch, 2.2 * inch, 1 * inch, 1 * inch, 1 * inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#4F46E5")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F9")]),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('TOPPADDING', (0, 1), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 20))

    # Individual candidate details
    for c in candidates:
        elements.append(Paragraph(
            f"<b>{c.get('rank', '')}. {c.get('name', '')}</b>",
            styles['Heading3'],
        ))

        if c.get("matched_skills"):
            skills_text = ", ".join(sorted(s.title() for s in c["matched_skills"]))
            elements.append(Paragraph(f"<b>Matched Skills:</b> {skills_text}", styles['Normal']))

        if c.get("missing_skills"):
            missing_text = ", ".join(sorted(s.title() for s in c["missing_skills"]))
            elements.append(Paragraph(f"<b>Missing Skills:</b> {missing_text}", styles['Normal']))

        if c.get("recommendations"):
            for rec in c["recommendations"][:3]:
                elements.append(Paragraph(f"• {rec}", styles['Normal']))

        elements.append(Spacer(1, 12))

    doc.build(elements)
    return buffer.getvalue()
