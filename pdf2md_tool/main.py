
import argparse
import os
from .gui.pdf2md_gui import main_gui
from .core.pdf_to_md import convert_pdf_to_md
from .core.pdf_to_md_docling import convert_pdf_docling
from .core.batch_processing import process_directory
from .core.logger_setup import setup_logger

def main():
    parser = argparse.ArgumentParser(description="PDF to Markdown Converter")
    parser.add_argument("input_path", nargs="?", help="Path to the PDF file or directory.")
    parser.add_argument("-o", "--out", help="Path to the output directory.")
    parser.add_argument("--engine", choices=["pymupdf", "docling"], default="docling", help="Conversion engine to use.")
    parser.add_argument("--dir", action="store_true", help="Batch processing of a directory.")

    args = parser.parse_args()
    logger = setup_logger()

    if args.input_path:
        # CLI mode
        logger.info("Running in CLI mode.")
        output_dir = args.out or os.getcwd()

        if args.dir:
            if not os.path.isdir(args.input_path):
                logger.error(f"Input path is not a directory for batch mode: {args.input_path}")
                return
            process_directory(args.input_path, output_dir, args.engine)
        else:
            if not os.path.isfile(args.input_path):
                logger.error(f"Input path is not a file: {args.input_path}")
                return
            
            try:
                if args.engine == "docling":
                    convert_pdf_docling(args.input_path, output_dir)
                else:
                    convert_pdf_to_md(args.input_path, output_dir)
                logger.info(f"Successfully converted {args.input_path}")
            except Exception as e:
                logger.error(f"Failed to convert {args.input_path}: {e}")

    else:
        # GUI mode
        logger.info("Running in GUI mode.")
        main_gui()

if __name__ == "__main__":
    main()
