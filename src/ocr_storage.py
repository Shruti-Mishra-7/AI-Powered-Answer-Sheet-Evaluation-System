import json
from pathlib import Path


def save_ocr_results(pages, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    document = {
        "total_pages": len(pages),
        "total_regions": sum(
            page["total_regions"] for page in pages
        ),
        "pages": pages
    }

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            document,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_path


def load_ocr_results(input_path):
    input_path = Path(input_path)

    with input_path.open("r", encoding="utf-8") as file:
        document = json.load(file)

    return document