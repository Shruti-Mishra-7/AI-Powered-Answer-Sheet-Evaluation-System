from pathlib import Path
import pypdfium2 as pdfium

# validating if the file exists and is a PDF.
from src.pdf_loader import load_pdf

def convert_pdf_to_images(file_path):
    # DRY Principle applied.
    total_pages = load_pdf(file_path)
    path = Path(file_path)

    output_folder = Path("output") / path.stem
    output_folder.mkdir(parents=True, exist_ok=True)

    image_paths = []

    # accessing individual pages
    with pdfium.PdfDocument(path) as pdf:
       for i in range(total_pages):
           page = pdf[i]

           # converting pages into images
           bitmap = page.render(scale=2)
           image = bitmap.to_pil()

           output_file = output_folder / f"page_{i+1}.png"
           image.save(output_file)
           image_paths.append(output_file)

           image.close()
           bitmap.close()
           page.close()

    return image_paths

if __name__ == "__main__":
    path = input("Enter PDF path: ")

    image_paths = convert_pdf_to_images(path)
    print(image_paths)