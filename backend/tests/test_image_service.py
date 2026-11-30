"""Unit tests for in-memory image decoding service (Week 8 - Member A)."""

import io
import sys
import unittest
from pathlib import Path

from PIL import Image

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from services.image_service import decode_image_bytes


class TestImageService(unittest.TestCase):
    def _make_jpeg_bytes(self) -> bytes:
        buf = io.BytesIO()
        Image.new("RGB", (64, 64), (34, 197, 94)).save(buf, format="JPEG")
        return buf.getvalue()

    def _make_png_bytes(self) -> bytes:
        buf = io.BytesIO()
        Image.new("RGBA", (32, 32), (239, 68, 68, 255)).save(buf, format="PNG")
        return buf.getvalue()

    def test_decode_valid_jpeg(self):
        arr = decode_image_bytes(self._make_jpeg_bytes())
        self.assertEqual(arr.shape, (64, 64, 3))

    def test_decode_valid_png_converts_to_bgr(self):
        arr = decode_image_bytes(self._make_png_bytes())
        self.assertEqual(arr.shape, (32, 32, 3))

    def test_decode_empty_bytes_raises_value_error(self):
        with self.assertRaises(ValueError):
            decode_image_bytes(b"")

    def test_decode_svg_or_corrupt_bytes_raises(self):
        with self.assertRaises(Exception):
            decode_image_bytes(b"<svg xmlns='http://www.w3.org/2000/svg'></svg>")


if __name__ == "__main__":
    unittest.main()
