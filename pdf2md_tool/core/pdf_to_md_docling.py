
from docling.document_converter import DocumentConverter
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
import os
import tempfile

def convert_pdf_docling(pdf_path, out_dir=None, lang=None):
    if not out_dir:
        out_dir = os.path.dirname(pdf_path)
    os.makedirs(out_dir, exist_ok=True)

    # Применяем OCRmyPDF для улучшения распознавания текста
    try:
        import ocrmypdf
        # Создаем временный файл для хранения PDF с OCR-слоем
        with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as temp_pdf:
            temp_pdf_path = temp_pdf.name
        
        # Применяем OCRmyPDF с русским языковым пакетом
        ocrmypdf.ocr(
            pdf_path,
            temp_pdf_path,
            language='rus',
            deskew=True,  # Поворот страниц для исправления наклона
            clean=True,   # Очистка изображения перед OCR
            force_ocr=True  # Принудительное применение OCR даже к текстовым PDF
        )
        
        # Используем временный файл с OCR для дальнейшей конвертации
        processing_pdf_path = temp_pdf_path
    except ImportError:
        # Если ocrmypdf не установлен, используем исходный файл
        print("OCRmyPDF is not installed. Using original PDF file for conversion.")
        processing_pdf_path = pdf_path
    except Exception as e:
        # Если возникла ошибка применении OCRmyPDF, используем исходный файл
        print(f"Error applying OCRmyPDF: {e}. Using original PDF file for conversion.")
        processing_pdf_path = pdf_path

    # Подготовка конфигурации для DocumentConverter
    from docling.document_converter import PdfFormatOption
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = True  # Включаем OCR
    if lang:
        # Устанавливаем язык для OCR. Docling ожидает список языков.
        # 'rus' - это код русского языка для EasyOCR.
        pipeline_options.ocr_options = EasyOcrOptions(lang=[lang])

    converter = DocumentConverter(format_options={"pdf": PdfFormatOption(pipeline_options=pipeline_options)})
    md = converter.convert(processing_pdf_path).document.export_to_markdown()
    md_path = os.path.join(out_dir, os.path.splitext(os.path.basename(pdf_path))[0] + ".md")
    with open(md_path, "w", encoding="utf-8", errors="replace") as f:
        f.write(md)
    
    # Удаляем временный файл, если он был создан
    if 'temp_pdf_path' in locals() and os.path.exists(temp_pdf_path):
        os.remove(temp_pdf_path)
