
from docling.document_converter import DocumentConverter
import os

def convert_pdf_docling(pdf_path, out_dir=None):
    if not out_dir:
        out_dir = os.path.dirname(pdf_path)
    os.makedirs(out_dir, exist_ok=True)
    converter = DocumentConverter()
    md = converter.convert(pdf_path).document.export_to_markdown()
    md_path = os.path.join(out_dir, os.path.splitext(os.path.basename(pdf_path))[0] + ".md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
