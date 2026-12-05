import py_compile
import os

base = r"c:\Users\sesha_umo0m6c\DocuFlow-AI"
files = [
    os.path.join(base, "app.py"),
    os.path.join(base, "api_key_test.py"),
    os.path.join(base, "src", "document_processor.py"),
    os.path.join(base, "src", "document_classifier.py"),
    os.path.join(base, "src", "information_extractor.py"),
    os.path.join(base, "src", "llm_client.py"),
    os.path.join(base, "src", "rag_pipeline.py"),
    os.path.join(base, "src", "report_generator.py"),
    os.path.join(base, "src", "summarizer.py"),
    os.path.join(base, "src", "__init__.py"),
    os.path.join(base, "test_extraction.py"),
    os.path.join(base, "test_pdf.py"),
    os.path.join(base, "test_rag.py"),
    os.path.join(base, "test_summary_export.py"),
]

print("=== PYTHON SYNTAX CHECK ===")
all_ok = True
for f in files:
    try:
        py_compile.compile(f, doraise=True)
        print(f"OK   {os.path.basename(f)}")
    except py_compile.PyCompileError as e:
        print(f"FAIL {os.path.basename(f)}: {e}")
        all_ok = False

print("\n=== REQUIREMENTS.TXT ENCODING CHECK ===")
req = os.path.join(base, "requirements.txt")
with open(req, "rb") as fh:
    data = fh.read()
print("Size:", len(data), "bytes")
print("First 20 bytes:", data[:20])
print("Has null bytes:", b"\x00" in data)
print("Starts with UTF-16 LE BOM (FF FE):", data[:2] == b"\xff\xfe")

# Try decoding as utf-8
try:
    data.decode("utf-8")
    print("Decodes as UTF-8: YES")
except UnicodeDecodeError as e:
    print("Decodes as UTF-8: NO ->", e)

# Try decoding as utf-16
try:
    text = data.decode("utf-16")
    print("Decodes as UTF-16: YES")
    print("First line:", repr(text.splitlines()[0]) if text.splitlines() else "(empty)")
except Exception as e:
    print("Decodes as UTF-16: NO ->", e)

print("\nAll syntax OK:", all_ok)
