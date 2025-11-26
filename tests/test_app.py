import os
import pytest
import shutil
from pdf2md_tool.core.pdf_to_md import convert_pdf_to_md
from pdf2md_tool.core.pdf_to_md_docling import convert_pdf_docling
from pdf2md_tool.core.batch_processing import process_directory
from pdf2md_tool.core.logger_setup import setup_logger
from tests.test_data_generator import create_test_pdf

@pytest.fixture(scope="module")
def test_data():
    test_dir = "test_data"
    output_dir = "test_output"
    os.makedirs(test_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    pdf1_path = os.path.join(test_dir, "test1.pdf")
    pdf2_path = os.path.join(test_dir, "test2.pdf")

    create_test_pdf(pdf1_path, "This is the first test PDF.")
    create_test_pdf(pdf2_path, "This is the second test PDF.")

    yield {"test_dir": test_dir, "output_dir": output_dir, "pdf1": pdf1_path, "pdf2": pdf2_path}

    shutil.rmtree(test_dir)
    shutil.rmtree(output_dir)

def test_pymupdf_conversion(test_data):
    convert_pdf_to_md(test_data["pdf1"], test_data["output_dir"])
    md_path = os.path.join(test_data["output_dir"], "test1.md")
    assert os.path.exists(md_path)
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert "This is the first test PDF." in content



def test_docling_conversion(test_data):

    convert_pdf_docling(test_data["pdf2"], test_data["output_dir"])

    md_path = os.path.join(test_data["output_dir"], "test2.md")

    assert os.path.exists(md_path)



def test_batch_processing(test_data):

    process_directory(test_data["test_dir"], test_data["output_dir"], engine="pymupdf")

    md1_path = os.path.join(test_data["output_dir"], "test1.md")

    md2_path = os.path.join(test_data["output_dir"], "test2.md")

    assert os.path.exists(md1_path)

    assert os.path.exists(md2_path)



def test_logging():

    logger = setup_logger()

    home = os.path.expanduser("~")

    log_path = os.path.join(home, ".pdf2md_tool", "logs", "pdf2md.log")

    assert os.path.exists(log_path)

    with open(log_path, "r", encoding="utf-8") as f:

        logs = f.read()

    assert "INFO" in logs



def test_file_not_found_error():

    with pytest.raises(Exception):

        convert_pdf_to_md("non_existent_file.pdf", "test_output")


import subprocess

def test_cli_conversion(test_data):
    pdf_path = test_data["pdf1"]
    output_dir = test_data["output_dir"]
    cmd = [
        "python",
        "-m",
        "pdf2md_tool.main",
        pdf_path,
        "--out",
        output_dir,
    ]
    subprocess.run(cmd, check=True)
    md_path = os.path.join(output_dir, "test1.md")
    assert os.path.exists(md_path)
