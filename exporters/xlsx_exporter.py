from openpyxl import Workbook

def export_documents_to_xlsx(documents, out_path):
    wb = Workbook()
    ws = wb.active
    ws.append(["protocol_number","date","subject","sender","document_type","comments","archived_folder","source"])
    for d in documents:
        ws.append([
            d.get("protocol_number"),
            d.get("date"),
            d.get("subject"),
            d.get("sender"),
            d.get("document_type"),
            d.get("comments"),
            d.get("archived_folder"),
            d.get("source"),
        ])
    wb.save(out_path)
