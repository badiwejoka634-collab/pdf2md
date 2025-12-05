
import os
from .logger_setup import setup_logger
from .pdf_to_md import convert_pdf_to_md
from .pdf_to_md_docling import convert_pdf_docling

def process_directory(src_dir, out_dir, engine="pymupdf", lang=None):
    """
    Processes all PDF files in a source directory and saves the Markdown output
    to the output directory.
    """
    logger = setup_logger()
    logger.info(f"Starting batch processing for directory: {src_dir}")
    
    if not os.path.isdir(src_dir):
        logger.error(f"Source path is not a directory: {src_dir}")
        raise ValueError("Source path must be a directory for batch processing.")

    pdf_files = [f for f in os.listdir(src_dir) if f.lower().endswith(".pdf")]

    if not pdf_files:
        logger.warning(f"No PDF files found in directory: {src_dir}")
        return

    logger.info(f"Found {len(pdf_files)} PDF file(s) to convert.")

    for pdf_file in pdf_files:
        pdf_path = os.path.join(src_dir, pdf_file)
        try:
            logger.info(f"Converting file: {pdf_path} with engine: {engine}")
            if engine == "docling":
                convert_pdf_docling(pdf_path, out_dir, lang=lang)
            else:
                convert_pdf_to_md(pdf_path, out_dir)
            logger.info(f"Successfully converted: {pdf_file}")
        except Exception as e:
            logger.error(f"Failed to convert {pdf_file}: {e}")

    logger.info("Batch processing finished.")
