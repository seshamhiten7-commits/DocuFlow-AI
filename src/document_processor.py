from pypdf import PdfReader


def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(f"--- Page {page_number} ---\n{text}")
    full_text = "\n".join(pages)

    # Check whether any real text was found (scanned PDFs have none)
    has_text = any(len(p.split("\n", 1)[-1].strip()) > 0 for p in pages)
    if not has_text:
        raise ValueError(
            "No selectable text found. This may be a scanned PDF. "
            "OCR is not supported in this version."
        )
    return full_text