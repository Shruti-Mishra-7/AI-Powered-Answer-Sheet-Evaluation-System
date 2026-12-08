from paddleocr import PaddleOCR
from src.image_preprocessor import load_valid_image


class OCREngine:

    def __init__(self):
        self.ocr = PaddleOCR()

    def extract_page(self, image_path, page_number=1):
        image = load_valid_image(image_path)

        results = list(self.ocr.predict(image))

        if len(results) != 1:
            raise RuntimeError("Unexpected OCR result count.")

        result = results[0]

        texts = result["rec_texts"]
        scores = result["rec_scores"]
        polygons = result["rec_polys"]
        boxes = result["rec_boxes"]

        regions = []

        for region_id, (text, score, polygon, box) in enumerate(
            zip(texts, scores, polygons, boxes, strict=True),
            start=1
        ):
            regions.append({
                "region_id": region_id,
                "text": text,
                "confidence": float(score),
                "polygon": polygon.tolist(),
                "bbox": box.tolist()
            })

        return {
            "page_number": page_number,
            "image_path": str(image_path),
            "total_regions": len(regions),
            "raw_text": "\n".join(
                region["text"] for region in regions
            ),
            "regions": regions
        }


    def extract_document(self, image_paths):
        pages = []

        for page_number, image_path in enumerate(
            image_paths, start=1
        ):
            page = self.extract_page(image_path, page_number)

            pages.append(page)

        return pages


if __name__ == "__main__":
    engine = OCREngine()

    image_paths = [
        "data/answer_sheet.png",
        "data/diag.png"
    ]

    pages = engine.extract_document(image_paths)

    print("Total pages:", len(pages))

    for page in pages:
        print("\nPage number:", page["page_number"])
        print("Image path:", page["image_path"])
        print("Total regions:", page["total_regions"])