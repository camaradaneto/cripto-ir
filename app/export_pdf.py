from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def exportar_pdf(dados, path):
    doc = SimpleDocTemplate(path)
    styles = getSampleStyleSheet()
    flow = []

    for d in dados:
        flow.append(Paragraph(str(d), styles["Normal"]))

    doc.build(flow)
