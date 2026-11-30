"""Unit & Integration tests for AI classification and prediction service (Week 8 - Member A)."""

import asyncio
import io
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import settings
from services.ai_service import classify_waste_type, predict_waste_image


class _FakeBox:
    def __init__(self, cls_id, conf, xyxy):
        self.cls = [cls_id]
        self.conf = [conf]
        self.xyxy = [_FakeTensor(xyxy)]


class _FakeTensor:
    def __init__(self, values):
        self._values = values

    def tolist(self):
        return list(self._values)


class _FakeModel:
    names = {0: "battery", 1: "plastic_bottle", 2: "plastic_bag"}

    def __init__(self, boxes):
        self._boxes = boxes

    def predict(self, _img, conf=0.5, verbose=False):
        return [SimpleNamespace(boxes=self._boxes)]


class TestAiService(unittest.TestCase):
    def _make_jpeg_bytes(self) -> bytes:
        buf = io.BytesIO()
        Image.new("RGB", (64, 64), (16, 185, 129)).save(buf, format="JPEG")
        return buf.getvalue()

    def test_classify_all_22_classes(self):
        for cls_name in settings.RECYCLABLE:
            wtype, color, guide = classify_waste_type(cls_name)
            self.assertEqual(wtype, "RECYCLABLE")
            self.assertEqual(color, "#22c55e")
            self.assertTrue(len(guide) > 10)

        for cls_name in settings.NON_RECYCLABLE:
            wtype, color, guide = classify_waste_type(cls_name)
            self.assertEqual(wtype, "NON_RECYCLABLE")
            self.assertEqual(color, "#64748b")
            self.assertTrue(len(guide) > 10)

        for cls_name in settings.HAZARDOUS:
            wtype, color, guide = classify_waste_type(cls_name)
            self.assertEqual(wtype, "HAZARDOUS")
            self.assertEqual(color, "#ef4444")
            self.assertTrue(len(guide) > 10)

    def test_classify_unknown_class(self):
        wtype, color, _ = classify_waste_type("unrecognized_object")
        self.assertEqual(wtype, "UNKNOWN")
        self.assertEqual(color, "#64748b")

    def test_predict_multi_detection_sorted_by_confidence(self):
        fake_boxes = [
            _FakeBox(2, 0.65, [10, 10, 50, 50]),
            _FakeBox(0, 0.94, [5, 5, 40, 40]),
        ]
        with patch("services.ai_service.get_model", return_value=_FakeModel(fake_boxes)):
            res = asyncio.run(predict_waste_image(None, conf_threshold=0.5, file_content=self._make_jpeg_bytes()))

        self.assertEqual(res["class"], "battery")
        self.assertEqual(res["type"], "HAZARDOUS")
        self.assertEqual(res["confidence"], 94.0)
        self.assertEqual(res["total_detected"], 2)
        self.assertIsInstance(res["inference_time_ms"], float)
        self.assertEqual(res["detections"][0]["class"], "battery")
        self.assertEqual(res["detections"][1]["class"], "plastic_bag")

    def test_predict_no_detections_returns_unknown(self):
        with patch("services.ai_service.get_model", return_value=_FakeModel([])):
            res = asyncio.run(predict_waste_image(None, conf_threshold=0.5, file_content=self._make_jpeg_bytes()))

        self.assertEqual(res["type"], "UNKNOWN")
        self.assertEqual(res["total_detected"], 0)
        self.assertEqual(res["detections"], [])

    def test_predict_empty_content_raises(self):
        with self.assertRaises(ValueError):
            asyncio.run(predict_waste_image(None, conf_threshold=0.5, file_content=b""))


if __name__ == "__main__":
    unittest.main()
