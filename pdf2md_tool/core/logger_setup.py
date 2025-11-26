
import os
import logging

def setup_logger():
    home = os.path.expanduser("~")
    log_dir = os.path.join(home, ".pdf2md_tool", "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "pdf2md.log")

    logger = logging.getLogger("pdf2md")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)
    return logger
