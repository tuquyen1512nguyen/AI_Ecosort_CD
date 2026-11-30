"""Integration tests for POST /api/predict validation and error codes (Week 8 - Member A)."""

import asyncio
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi import HTTPException, UploadFile, status
from starlette.datastructures import Headers

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import settings
from api.predict import predict


class TestPredictApiValidation(unittest.TestCase):
    def _make_upload(self, filename: str, content: bytes, content_type: str) -> UploadFile:
        headers = Headers({"content-type": content_type})
        return UploadFile(file=io.BytesIO(content), filename=filename, headers=headers)

    def test_reject_svg_disguised_as_jpg(self):
        upload = self._make_upload(
            "sample_bottle.jpg",
            b"<svg xmlns='http://www.w3.org/2000/svg'></svg>",
            "image/svg+xml",
        )
        with self.assertRaises(HTTPException) as ctx:
            asyncio.run(predict(file=upload, confidence=0.5))
        self.assertEqual(ctx.exception.status_code, status.HTTP_400_BAD_REQUEST)

    def test_reject_empty_file(self):
        upload = self._make_upload("empty.jpg", b"", "image/jpeg")
        with self.assertRaises(HTTPException) as ctx:
            asyncio.run(predict(file=upload, confidence=0.5))
        self.assertEqual(ctx.exception.status_code, status.HTTP_400_BAD_REQUEST)

    def test_reject_oversized_file_over_10mb(self):
        oversized = b"\xff" * (settings.MAX_UPLOAD_SIZE_BYTES + 1)
        upload = self._make_upload("huge.jpg", oversized, "image/jpeg")
        with self.assertRaises(HTTPException) as ctx:
            asyncio.run(predict(file=upload, confidence=0.5))
        self.assertEqual(ctx.exception.status_code, status.HTTP_413_CONTENT_TOO_LARGE)

    def test_valid_file_passes_to_service(self):
        fake_response = {
            "class": "plastic_bottle",
            "vietnamese_name": "Chai Nhựa (PET/HDPE)",
            "type": "RECYCLABLE",
            "confidence": 91.5,
            "color": "#22c55e",
            "guide": "Rửa sạch và bóp dẹp.",
            "total_detected": 1,
            "inference_time_ms": 75.2,
            "detections": [],
        }
        upload = self._make_upload("bottle.jpg", b"fake-jpeg-bytes", "image/jpeg")
        with patch("api.predict.predict_waste_image", return_value=fake_response) as mock_fn:
            res = asyncio.run(predict(file=upload, confidence=0.75))
        self.assertEqual(res["class"], "plastic_bottle")
        mock_fn.assert_called_once()


if __name__ == "__main__":
    unittest.main()
