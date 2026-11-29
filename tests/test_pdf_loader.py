import pytest
import pypdfium2 as pdfium
from src.pdf_loader import load_pdf


def test_valid_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    with pdfium.PdfDocument.new() as pdf:
        for i in range(3):
            page = pdf.new_page(595, 842)
            page.close()

        pdf.save(pdf_path)

    assert load_pdf(pdf_path) == 3

def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_pdf(tmp_path / "missing.pdf")


def test_wrong_extension(tmp_path):
    wrong_file = tmp_path / "sample.png"
    wrong_file.write_text("Sample content")

    with pytest.raises(ValueError):
        load_pdf(wrong_file)


def test_invalid_pdf(tmp_path):
    invalid_pdf = tmp_path / "invalid.pdf"
    invalid_pdf.write_text("This is not a real PDF.")
    with pytest.raises(pdfium.PdfiumError):
        load_pdf(invalid_pdf)