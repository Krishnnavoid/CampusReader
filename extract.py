"""Rebuild the page-numbered text from the included policy PDF."""
import json
from pathlib import Path
from PyPDF2 import PdfReader

root = Path(__file__).resolve().parent
reader = PdfReader(root / "policy.pdf")
pages = [" ".join(page.extract_text().split()) for page in reader.pages]
(root / "pages.json").write_text(json.dumps(pages), encoding="utf8")
