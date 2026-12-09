from pathlib import Path

from src.pdf_renderer import convert_pdf_to_images
from src.ocr_engine import OCREngine
from src.ocr_storage import save_ocr_results, load_ocr_results


def process_document(file_path):
    path = Path(file_path)

    if path.suffix.lower() == ".pdf":
        image_paths = convert_pdf_to_images(path)
    else:
        image_paths = [path]

    engine = OCREngine()

    pages = engine.extract_document(image_paths)

    output_path = Path("output") / path.stem / "ocr_raw.json"

    return save_ocr_results(pages, output_path)


if __name__ == "__main__":
    file_path = input("Enter PDF or image path: ").strip().strip('"')

    saved_path = process_document(file_path)

    document = load_ocr_results(saved_path)

    print("\nOCR processing completed.")
    print("Total pages:", document["total_pages"])
    print("Total regions:", document["total_regions"])
    print("JSON saved at:", saved_path)

    print("\nFirst page text:")
    print(document["pages"][0]["raw_text"])