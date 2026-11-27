import os
import gradio as gr

from src.document_processor import extract_text_from_pdf
from src.document_classifier import classify_document
from src.information_extractor import extract_invoice_fields, find_missing_fields
from src.rag_pipeline import index_document, answer_question
from src.summarizer import summarize_document
from src.report_generator import export_records

# Memory for processed documents: filename -> {"text": ..., "record": ...}
documents = {}

ERROR_MESSAGE = (
    "Something went wrong. Please check your internet connection, "
    "API key and OpenAI billing, then try again."
)


def process_pdf(file):
    if file is None:
        return "Please upload a PDF first.", {}, "", gr.update()

    path = file if isinstance(file, str) else file.name
    filename = os.path.basename(path)

    try:
        text = extract_text_from_pdf(path)
        doc_type = classify_document(text)
        chunk_count = index_document(text, filename)

        record = None
        fields = {"document_type": doc_type, "source_filename": filename}
        status = f"Document type: {doc_type}. Indexed {chunk_count} chunk(s)."

        if doc_type == "invoice":
            record = extract_invoice_fields(text, filename, doc_type)
            fields = record
            missing = find_missing_fields(record)
            if missing:
                status += " Missing fields: " + ", ".join(missing)
            else:
                status += " All fields found."
    except ValueError as error:
        return str(error), {}, "", gr.update()
    except Exception as error:
        print("Error:", error)
        return ERROR_MESSAGE, {}, "", gr.update()

    documents[filename] = {"text": text, "record": record}
    dropdown = gr.Dropdown(choices=list(documents.keys()), value=filename)
    return status, fields, text, dropdown


def ask(question, filename):
    if not filename:
        return "Please process a document first.", ""
    if not question or question.strip() == "":
        return "Please type a question.", ""
    try:
        answer, sources = answer_question(question, filename)
    except Exception as error:
        print("Error:", error)
        return ERROR_MESSAGE, ""
    return answer, "\n".join(sources)


def summarize(filename):
    if not filename:
        return "Please process a document first."
    try:
        return summarize_document(documents[filename]["text"])
    except Exception as error:
        print("Error:", error)
        return ERROR_MESSAGE


def export_csv():
    records = []
    for doc in documents.values():
        if doc["record"] is not None:
            records.append(doc["record"])
    if len(records) == 0:
        return None, "No processed invoices to export yet."
    path = export_records(records)
    return path, f"Exported {len(records)} invoice(s)."


with gr.Blocks(title="DocuFlow AI") as demo:
    gr.Markdown("# DocuFlow AI\nIntelligent document processing for invoices and reports.")
    doc_dropdown = gr.Dropdown(label="Selected document", choices=[])

    with gr.Tab("Upload & Extract"):
        file_input = gr.File(label="Upload a PDF", file_types=[".pdf"])
        process_btn = gr.Button("Process document")
        status_box = gr.Textbox(label="Status")
        fields_box = gr.JSON(label="Extracted fields")
        text_box = gr.Textbox(label="Extracted text", lines=10)

    with gr.Tab("Ask Documents"):
        question_box = gr.Textbox(label="Your question")
        ask_btn = gr.Button("Ask")
        answer_box = gr.Textbox(label="Answer")
        sources_box = gr.Textbox(label="Sources")

    with gr.Tab("Summarize"):
        summary_btn = gr.Button("Generate summary")
        summary_box = gr.Textbox(label="Summary", lines=10)

    with gr.Tab("Export CSV"):
        export_btn = gr.Button("Export extracted invoices")
        export_status = gr.Textbox(label="Status")
        csv_file = gr.File(label="Download CSV")

    process_btn.click(
        process_pdf,
        inputs=file_input,
        outputs=[status_box, fields_box, text_box, doc_dropdown],
    )
    ask_btn.click(ask, inputs=[question_box, doc_dropdown], outputs=[answer_box, sources_box])
    summary_btn.click(summarize, inputs=doc_dropdown, outputs=summary_box)
    export_btn.click(export_csv, inputs=None, outputs=[csv_file, export_status])

demo.launch()