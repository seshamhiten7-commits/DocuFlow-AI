# DocuFlow AI

Intelligent document processing assistant for invoices and business reports.

## Features
- PDF upload and text extraction (pypdf)
- Document classification: invoice, report, other
- Invoice field extraction into structured JSON (OpenAI, JSON mode)
- Document Q&A using RAG (ChromaDB + OpenAI embeddings) with page sources
- Short document summaries
- CSV export of extracted invoice data
- Gradio web interface

## Tech stack
Python 3.11, OpenAI API (gpt-4.1-mini, text-embedding-3-small), LangChain,
ChromaDB, Pandas, Gradio, python-dotenv

## Setup
1. Create and activate a virtual environment:
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
2. Install packages:
   pip install -r requirements.txt
3. Copy .env.example to .env and add your OpenAI API key.
4. Run the app:
   python app.py
5. Open the local URL shown in the terminal.

## Usage
1. Upload a PDF in "Upload & Extract" and click Process.
2. Ask questions in "Ask Documents".
3. Generate a summary in "Summarize".
4. Download extracted invoices in "Export CSV".

## Project structure
- app.py: Gradio interface
- src/llm_client.py: shared OpenAI helper
- src/document_processor.py: PDF text extraction
- src/document_classifier.py: document type classification
- src/information_extractor.py: invoice field extraction and validation
- src/rag_pipeline.py: chunking, embeddings, ChromaDB, grounded Q&A
- src/summarizer.py: document summaries
- src/report_generator.py: CSV export

## Limitations
- Scanned PDFs are not supported (no OCR in this version).
- Only invoices and reports; PDF only.
- LLM output can contain mistakes, so verify important fields.
- Summaries use only the first 12,000 characters of a document.
- Prototype, not a production-grade secure document system.
- Use synthetic or public documents only.

## Future enhancements
OCR for scanned PDFs, DOCX and spreadsheet support, batch processing,
confidence indicators, authentication, Docker deployment.