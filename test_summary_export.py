from src.document_processor import extract_text_from_pdf
from src.document_classifier import classify_document
from src.information_extractor import extract_invoice_fields
from src.summarizer import summarize_document
from src.report_generator import export_records

text = extract_text_from_pdf("data/uploads/sample_invoice.pdf")

print("SUMMARY")
print(summarize_document(text))

doc_type = classify_document(text)
record = extract_invoice_fields(text, "sample_invoice.pdf", doc_type)
path = export_records([record])
print("\nCSV saved at:", path)