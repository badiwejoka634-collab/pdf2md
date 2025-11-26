
import fitz  # PyMuPDF
import os
from .logger_setup import setup_logger

def convert_pdf_to_md(pdf_path, out_dir=None):
    """
    Converts a PDF file to a Markdown file using PyMuPDF, extracting text and images.
    """
    logger = setup_logger()

    if not out_dir:
        out_dir = os.path.dirname(pdf_path)
    
    os.makedirs(out_dir, exist_ok=True)

    base_filename = os.path.splitext(os.path.basename(pdf_path))[0]
    md_path = os.path.join(out_dir, f"{base_filename}.md")
    img_dir = os.path.join(out_dir, "images", base_filename)

    if not os.path.exists(img_dir):
        os.makedirs(img_dir)

    try:
        doc = fitz.open(pdf_path)
        md_content = ""
        img_count = 0

        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            
            # Extract text
            md_content += page.get_text("text")
            md_content += "\n\n---\n\n"  # Page separator

            # Extract images
            image_list = page.get_images(full=True)
            for img_index, img in enumerate(image_list):
                xref = img[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                img_count += 1
                img_filename = f"image_{page_num + 1}_{img_index + 1}.{image_ext}"
                img_path = os.path.join(img_dir, img_filename)
                
                with open(img_path, "wb") as img_file:
                    img_file.write(image_bytes)
                
                # Add image reference to Markdown
                # Note: Creating a relative path for portability
                relative_img_path = os.path.join("images", base_filename, img_filename).replace("\\", "/")
                md_content += f"![{img_filename}]({relative_img_path})\n\n"

        with open(md_path, "w", encoding="utf-8") as md_file:
            md_file.write(md_content)

        logger.info(f"Successfully converted {pdf_path} to {md_path}")
        if img_count > 0:
            logger.info(f"Extracted {img_count} image(s) to {img_dir}")

    except Exception as e:
        logger.error(f"Error converting {pdf_path} with PyMuPDF: {e}")
        raise
    finally:
        if 'doc' in locals() and doc:
            doc.close()
