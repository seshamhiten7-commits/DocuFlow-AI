# Convert requirements.txt from UTF-16 LE to UTF-8 so pip can read it.
from pathlib import Path

req_path = Path(r"c:\Users\sesha_umo0m6c\DocuFlow-AI\requirements.txt")

# Read raw bytes and detect encoding
raw = req_path.read_bytes()
print("Before fix - has null bytes:", b"\x00" in raw)
print("Before fix - starts with UTF-16 BOM:", raw[:2] == b"\xff\xfe")

# Decode from UTF-16, then re-encode as UTF-8 (without BOM)
text = raw.decode("utf-16")
req_path.write_text(text, encoding="utf-8")

# Verify
verify = req_path.read_bytes()
print("After fix  - has null bytes:", b"\x00" in verify)
print("After fix  - starts with UTF-8 BOM:", verify[:3] == b"\xef\xbb\xbf")
print("First line:", repr(text.splitlines()[0]))
print("\nrequirements.txt converted to UTF-8 successfully.")
