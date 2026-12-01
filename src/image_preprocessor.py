from pathlib import Path
import cv2


def load_valid_image(image_path):
    path = Path(image_path)

    if not path.is_file():
        raise FileNotFoundError(f"Image does not exist: {path}")

    supported_formats = {".png", ".jpg", ".jpeg"}

    if path.suffix.lower() not in supported_formats:
        raise ValueError(f"Unsupported image format: {path}")

    image = cv2.imread(str(path))

    if image is None:
        raise ValueError(f"Corrupted or unreadable image: {path}")

    return image