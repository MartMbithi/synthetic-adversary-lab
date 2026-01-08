
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from llm_report_plugin.config import JOST_FONT_PATH

def RenderPDF(text: str, output_path: str):
    pdfmetrics.registerFont(TTFont("Jost", JOST_FONT_PATH))
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Jost", fontName="Jost", fontSize=11, leading=15))

    doc = SimpleDocTemplate(output_path)
    story = []

    for line in text.split("\n"):
        if line.strip():
            story.append(Paragraph(line, styles["Jost"]))
            story.append(Spacer(1, 8))

    doc.build(story)
