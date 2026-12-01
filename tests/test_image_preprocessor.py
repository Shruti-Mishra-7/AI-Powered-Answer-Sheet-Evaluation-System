import cv2
import numpy as np
import pytest

from src.image_preprocessor import load_valid_image


@pytest.mark.parametrize("extension", [".png", ".jpg"])
def test_valid_image(tmp_path, extension):

    image_path = tmp_path / f"sample{extension}"

    image = np.full((100, 100, 3), 255, dtype=np.uint8)

    assert cv2.imwrite(str(image_path), image)

    result = load_valid_image(image_path)

    assert isinstance(result, np.ndarray)
    assert result.shape == (100, 100, 3)


def test_missing_image(tmp_path):

    image_path = tmp_path / "missing.png"

    with pytest.raises(FileNotFoundError):
        load_valid_image(image_path)


def test_unsupported_format(tmp_path):

    image_path = tmp_path / "sample.txt"
    image_path.write_text("This is not an image.")

    with pytest.raises(ValueError, match="Unsupported"):
        load_valid_image(image_path)


def test_corrupted_image(tmp_path):

    image_path = tmp_path / "corrupted.png"
    image_path.write_text("Invalid image content.")

    with pytest.raises(ValueError, match="Corrupted"):
        load_valid_image(image_path)