from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(content, filename="paper.pdf"):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    flowables = []

    for line in content.split("\n"):
        flowables.append(Paragraph(line, styles["Normal"]))

    doc.build(flowables)

    return filename