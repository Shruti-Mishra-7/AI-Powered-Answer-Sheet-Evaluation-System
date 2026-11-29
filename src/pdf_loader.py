from pathlib import Path
import pypdfium2 as pdfium


def load_pdf(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("File does not exist.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are accepted.")

    with pdfium.PdfDocument(path) as pdf:
        return len(pdf)

# Main Guard
if __name__ == "__main__":
    file_path = input("Enter PDF path: ")

    try:
        result = load_pdf(file_path)
        print("Total pages:", result)

    except (FileNotFoundError, ValueError, pdfium.PdfiumError) as error:
        print(error)