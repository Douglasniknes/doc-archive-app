from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas

def export_document_to_pdf(doc, out_path):
    c = canvas.Canvas(out_path, pagesize=landscape(A4))
    text = c.beginText(40, 500)
    text.setFont("Helvetica", 12)
    text.textLine(f"Protocol: {doc.get('protocol_number')}")
    text.textLine(f"Date: {doc.get('date')}")
    text.textLine(f"Subject: {doc.get('subject')}")
    text.textLine("---")
    text.textLines(doc.get('body','')[:2000])
    c.drawText(text)
    c.showPage()
    c.save()
