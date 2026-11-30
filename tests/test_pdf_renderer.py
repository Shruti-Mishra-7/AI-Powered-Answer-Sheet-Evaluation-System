import pytest
import pypdfium2 as pdfium
from src.pdf_renderer import convert_pdf_to_images


def test_pdf_rendering(tmp_path, monkeypatch):
    pdf_path = tmp_path / "sample.pdf"

    with pdfium.PdfDocument.new() as pdf:
        for i in range(3):
            page = pdf.new_page(595, 842)
            page.close()

        pdf.save(pdf_path)

    monkeypatch.chdir(tmp_path)

    image_paths = convert_pdf_to_images(pdf_path)

    assert len(image_paths) == 3

    for i in range(len(image_paths)):
        assert image_paths[i].is_file()
        assert image_paths[i].name == f"page_{i+1}.png"


def test_missing_pdf(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with pytest.raises(FileNotFoundError):
        convert_pdf_to_images(tmp_path / "missing.pdf")

    assert not (tmp_path / "output").exists()