
import PySimpleGUI as sg
import threading
import os
from ..core.logger_setup import setup_logger
from ..core.batch_processing import process_directory
from ..core.pdf_to_md import convert_pdf_to_md
from ..core.pdf_to_md_docling import convert_pdf_docling

def run_task(src, out, is_dir, engine, window):
    logger = setup_logger()
    try:
        if is_dir:
            process_directory(src, out, engine)
        else:
            if engine == "docling":
                convert_pdf_docling(src, out)
            else:
                convert_pdf_to_md(src, out)
        logger.info("✅ Конвертация завершена")
        window["-STATUS-"].update("✅ Готово!")
    except Exception as e:
        logger.error(f"Ошибка: {e}")
        window["-STATUS-"].update(f"❌ Ошибка: {e}")

def main_gui():
    sg.theme("DarkGrey5")
    layout = [
        [sg.Text("Источник:"), sg.Input(key="-SRC-"), sg.FileBrowse("Файл"), sg.FolderBrowse("Каталог")],
        [sg.Text("Каталог назначения:"), sg.Input(key="-OUT-"), sg.FolderBrowse("Выбрать")],
        [sg.Checkbox("Пакетный режим (каталог)", key="-DIR-")],
        [sg.Text("Движок:"), sg.Combo(["pymupdf", "docling"], default_value="pymupdf", key="-ENGINE-")],
        [sg.Button("Конвертировать"), sg.Button("Выход")],
        [sg.Text("", key="-STATUS-", size=(70, 2))]
    ]
    window = sg.Window("PDF → Markdown Converter (v1.4)", layout)

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Выход"):
            break
        elif event == "Конвертировать":
            src = values["-SRC-"]
            out = values["-OUT-"] or os.getcwd()
            is_dir = values["-DIR-"]
            engine = values["-ENGINE-"]
            if not src:
                window["-STATUS-"].update("⚠️ Укажите источник.")
                continue
            window["-STATUS-"].update("⏳ Обработка...")
            threading.Thread(target=run_task, args=(src, out, is_dir, engine, window), daemon=True).start()
    window.close()
