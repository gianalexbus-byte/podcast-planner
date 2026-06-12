import io
from datetime import datetime

from docx import Document
from docx.shared import Pt, RGBColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def _md_to_plain(text: str) -> str:
    import re
    text = re.sub(r"#{1,6}\s+", "", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)
    return text


def export_docx(content: dict, podcast_topic: str) -> bytes:
    doc = Document()

    title = doc.add_heading(f"Контент-план: {podcast_topic}", 0)
    title.runs[0].font.color.rgb = RGBColor(0x1F, 0x77, 0xB4)

    doc.add_paragraph(
        f"Создано: {datetime.now().strftime('%d.%m.%Y %H:%M')}",
        style="Body Text",
    )
    doc.add_paragraph("")

    step_labels = {
        "ideas": "Шаг 1 — Идеи выпусков",
        "content_plan": "Шаг 2 — Контент-план",
        "episode": "Шаг 3 — Структура эпизода",
        "descriptions": "Шаг 4 — Описания",
        "script": "Шаг 5 — Сценарий",
    }

    for key, label in step_labels.items():
        if key in content and content[key]:
            doc.add_heading(label, level=1)
            for line in content[key].split("\n"):
                stripped = line.strip()
                if not stripped:
                    doc.add_paragraph("")
                    continue
                if stripped.startswith("## "):
                    doc.add_heading(stripped[3:], level=2)
                elif stripped.startswith("### "):
                    doc.add_heading(stripped[4:], level=3)
                elif stripped.startswith("# "):
                    doc.add_heading(stripped[2:], level=1)
                elif stripped.startswith("- ") or stripped.startswith("* "):
                    p = doc.add_paragraph(style="List Bullet")
                    p.add_run(_md_to_plain(stripped[2:]))
                else:
                    p = doc.add_paragraph()
                    p.add_run(_md_to_plain(stripped))
            doc.add_page_break()

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()


def export_pdf(content: dict, podcast_topic: str) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    styles = getSampleStyleSheet()
    style_normal = ParagraphStyle(
        "Normal_RU",
        parent=styles["Normal"],
        fontSize=10,
        leading=14,
        spaceAfter=4,
        encoding="utf-8",
    )
    style_h1 = ParagraphStyle(
        "H1_RU",
        parent=styles["Heading1"],
        fontSize=16,
        spaceAfter=8,
        textColor=(0.12, 0.47, 0.71),
    )
    style_h2 = ParagraphStyle(
        "H2_RU",
        parent=styles["Heading2"],
        fontSize=13,
        spaceAfter=6,
    )

    story = []

    story.append(Paragraph(f"Контент-план: {podcast_topic}", style_h1))
    story.append(Paragraph(
        f"Создано: {datetime.now().strftime('%d.%m.%Y %H:%M')}",
        style_normal,
    ))
    story.append(Spacer(1, 0.5 * cm))

    step_labels = {
        "ideas": "Шаг 1 — Идеи выпусков",
        "content_plan": "Шаг 2 — Контент-план",
        "episode": "Шаг 3 — Структура эпизода",
        "descriptions": "Шаг 4 — Описания",
        "script": "Шаг 5 — Сценарий",
    }

    for key, label in step_labels.items():
        if key in content and content[key]:
            story.append(Paragraph(label, style_h1))
            for line in content[key].split("\n"):
                stripped = line.strip()
                if not stripped:
                    story.append(Spacer(1, 0.2 * cm))
                    continue
                text = _md_to_plain(stripped)
                if stripped.startswith("## ") or stripped.startswith("### "):
                    story.append(Paragraph(text, style_h2))
                else:
                    story.append(Paragraph(text, style_normal))

    doc.build(story)
    return buf.getvalue()
