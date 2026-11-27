from src.document_processor import extract_text_from_pdf
from src.rag_pipeline import index_document, answer_question

text = extract_text_from_pdf("data/uploads/sample_invoice.pdf")
count = index_document(text, "sample_invoice.pdf")
print("Chunks indexed:", count)

questions = [
    "What is the payment method?",
    "When is the invoice due?",
    "Who is the CEO of the supplier?",
    "Who is the supplier?",
    "What is the total amount paid?"
]
for q in questions:
    answer, sources = answer_question(q, "sample_invoice.pdf")
    print("\nQ:", q)
    print("A:", answer)
    print("Sources:", sources)