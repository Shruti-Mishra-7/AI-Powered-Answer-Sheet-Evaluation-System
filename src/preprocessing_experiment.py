from pathlib import Path
from time import perf_counter
import cv2
from paddleocr import PaddleOCR
from src.image_preprocessor import load_valid_image


image_path = Path(input("Enter image path: ").strip('"'))

image = load_valid_image(image_path)

# Grayscale conversion
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Normal binary image
binary = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    21,
    15
)

# Inverted binary image
inverted = cv2.bitwise_not(binary)

# Save experimental images
output_folder = Path("output/preprocessing_experiment")
output_folder.mkdir(parents=True, exist_ok=True)

binary_path = output_folder / "binary.png"
inverted_path = output_folder / "inverted.png"

if not cv2.imwrite(str(binary_path), binary):
    raise OSError("Failed to save binary image.")

if not cv2.imwrite(str(inverted_path), inverted):
    raise OSError("Failed to save inverted image.")

# Initialize OCR only once
ocr = PaddleOCR()

experiments = {
    "Original": image_path,
    "Binary": binary_path,
    "Inverted": inverted_path
}

for name, path in experiments.items():

    print("\n" + "=" * 50)
    print("TEST:", name)
    print("=" * 50)

    start = perf_counter()

    results = list(ocr.predict(str(path)))

    end = perf_counter()

    total_regions = 0

    for page in results:
        texts = page["rec_texts"]

        total_regions += len(texts)

        for text in texts:
            print(text)

    print("\nRecognized text regions:", total_regions)
    print("Execution time:", round(end - start, 2), "seconds")