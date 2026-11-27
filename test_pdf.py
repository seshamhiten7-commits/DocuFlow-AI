from src.document_processor import extract_text_from_pdf

file_path = "data/uploads/sample_invoice.pdf"
text = extract_text_from_pdf(file_path)
print(text)