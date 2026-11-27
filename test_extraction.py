import json
from src.document_processor import extract_text_from_pdf
from src.document_classifier import classify_document
from src.information_extractor import extract_invoice_fields, find_missing_fields

path = "data/uploads/sample_invoice.pdf"

text = extract_text_from_pdf(path)
doc_type = classify_document(text)
print("Document type:", doc_type)

record = extract_invoice_fields(text, "sample_invoice.pdf", doc_type)
print(json.dumps(record, indent=2))
print("Missing fields:", find_missing_fields(record))